//! Line wrapping and truncation probes through the real GPUI line wrapper.

use gpui::{
    font, px, Boundary, IndentAdjustment, LineFragment, SharedString, TestAppContext, TextRun,
    TruncateFrom,
};
use serde_json::Value;
use std::io::{self, BufRead};

enum OwnedFragment {
    Text(usize),
    Element(f32, usize),
}

fn parse_fragments(values: &[Value], texts: &mut Vec<String>) -> Vec<OwnedFragment> {
    values
        .iter()
        .map(|value| {
            if let Some(text) = value["text"].as_str() {
                texts.push(text.to_string());
                OwnedFragment::Text(texts.len() - 1)
            } else {
                let element = &value["element"];
                OwnedFragment::Element(
                    element["width"].as_f64().expect("element width") as f32,
                    element["len_utf8"].as_u64().expect("element length") as usize,
                )
            }
        })
        .collect()
}

fn runs(case: &Value) -> Vec<TextRun> {
    case["runs"]
        .as_array()
        .expect("runs")
        .iter()
        .map(|len| TextRun {
            len: len.as_u64().expect("run length") as usize,
            ..Default::default()
        })
        .collect()
}

fn truncate_from(case: &Value) -> TruncateFrom {
    match case["from"].as_str().expect("truncation direction") {
        "start" => TruncateFrom::Start,
        "end" => TruncateFrom::End,
        "middle" => TruncateFrom::Middle,
        other => panic!("unknown truncation direction {other}"),
    }
}

fn boundary_value(boundary: Boundary) -> Value {
    serde_json::json!({"ix": boundary.ix, "next_indent": boundary.next_indent})
}

fn truncation_value(text: SharedString, runs: &[TextRun]) -> Value {
    serde_json::json!({
        "text": text.as_ref(),
        "runs": runs.iter().map(|run| run.len).collect::<Vec<_>>(),
    })
}

fn main() {
    let cx = TestAppContext::single();
    let mut wrapper = cx
        .text_system()
        .line_wrapper(font(".ZedMono"), px(16.));
    for line in io::stdin().lock().lines() {
        let line = line.expect("stdin line");
        let case: Value = serde_json::from_str(&line).expect("case json");
        let id = case["id"].as_str().expect("case id");
        let wrap_width = px(case["width"].as_f64().expect("width") as f32);
        let value = match case["op"].as_str().expect("operation") {
            "wrap" => {
                let indent = match case["indent"].as_str().expect("indent") {
                    "none" => IndentAdjustment::NoIndent,
                    "same" => IndentAdjustment::SameIndent,
                    other => match other.strip_prefix("extra:") {
                        Some(columns) => {
                            IndentAdjustment::ExtraColumns(columns.parse().expect("columns"))
                        }
                        None => panic!("unknown indent {other}"),
                    },
                };
                let mut texts = Vec::new();
                let owned =
                    parse_fragments(case["fragments"].as_array().expect("fragments"), &mut texts);
                let fragments: Vec<LineFragment> = owned
                    .iter()
                    .map(|fragment| match fragment {
                        OwnedFragment::Text(index) => LineFragment::text(&texts[*index]),
                        OwnedFragment::Element(width, len_utf8) => {
                            LineFragment::element(px(*width), *len_utf8)
                        }
                    })
                    .collect();
                let boundaries: Vec<Value> = wrapper
                    .wrap_line(&fragments, wrap_width, indent)
                    .map(boundary_value)
                    .collect();
                Value::Array(boundaries)
            }
            "truncate" => {
                let case_runs = runs(&case);
                let (text, result_runs) = wrapper.truncate_line(
                    SharedString::from(case["text"].as_str().expect("text")),
                    wrap_width,
                    case["affix"].as_str().expect("affix"),
                    &case_runs,
                    truncate_from(&case),
                );
                truncation_value(text, &result_runs)
            }
            "truncate_wrapped" => {
                let case_runs = runs(&case);
                let (text, result_runs) = wrapper.truncate_wrapped_line(
                    SharedString::from(case["text"].as_str().expect("text")),
                    wrap_width,
                    case["max_lines"].as_u64().expect("max lines") as usize,
                    case["affix"].as_str().expect("affix"),
                    &case_runs,
                    truncate_from(&case),
                );
                let mut value = truncation_value(text, &result_runs);
                if case["check_wrap"].as_bool() == Some(true) {
                    let count = wrapper
                        .wrap_line(
                            &[gpui::LineFragment::text(value["text"].as_str().unwrap())],
                            wrap_width,
                            IndentAdjustment::SameIndent,
                        )
                        .count()
                        + 1;
                    value["wrap_count"] = serde_json::json!(count);
                }
                value
            }
            other => panic!("unknown operation {other}"),
        };
        println!(
            r#"{{"id":{},"value":{}}}"#,
            serde_json::to_string(id).unwrap(),
            serde_json::to_string(&value).unwrap()
        );
    }
}
