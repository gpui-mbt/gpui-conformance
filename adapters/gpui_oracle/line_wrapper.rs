//! Line wrapping probes through the real GPUI line wrapper.

use gpui::{font, px, Boundary, IndentAdjustment, LineFragment, TestAppContext};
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

fn boundary_value(boundary: Boundary) -> Value {
    serde_json::json!({"ix": boundary.ix, "next_indent": boundary.next_indent})
}

fn main() {
    let cx = TestAppContext::single();
    for line in io::stdin().lock().lines() {
        let line = line.expect("stdin line");
        let case: Value = serde_json::from_str(&line).expect("case json");
        let id = case["id"].as_str().expect("case id");
        let wrap_width = px(case["width"].as_f64().expect("width") as f32);
        let indent = match case["indent"].as_str().expect("indent") {
            "none" => IndentAdjustment::NoIndent,
            "same" => IndentAdjustment::SameIndent,
            other => match other.strip_prefix("extra:") {
                Some(columns) => IndentAdjustment::ExtraColumns(columns.parse().expect("columns")),
                None => panic!("unknown indent {other}"),
            },
        };
        let mut texts = Vec::new();
        let owned = parse_fragments(case["fragments"].as_array().expect("fragments"), &mut texts);
        let fragments: Vec<LineFragment> = owned
            .iter()
            .map(|fragment| match fragment {
                OwnedFragment::Text(index) => LineFragment::text(&texts[*index]),
                OwnedFragment::Element(width, len_utf8) => {
                    LineFragment::element(px(*width), *len_utf8)
                }
            })
            .collect();
        let mut wrapper = cx
            .text_system()
            .line_wrapper(font(".ZedMono"), px(16.));
        let boundaries: Vec<Value> = wrapper
            .wrap_line(&fragments, wrap_width, indent)
            .map(boundary_value)
            .collect();
        println!(
            r#"{{"id":{},"value":{}}}"#,
            serde_json::to_string(id).unwrap(),
            serde_json::to_string(&boundaries).unwrap()
        );
    }
}
