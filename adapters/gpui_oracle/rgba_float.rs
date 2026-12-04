//! Float RGBA alpha and opacity probes against the real GPUI color API.

use gpui::Rgba;
use serde_json::Value;
use std::io::{self, BufRead};

fn rounded(value: f32) -> f64 {
    ((value as f64) * 1_000_000.0).round() / 1_000_000.0
}

fn color_value(color: Rgba) -> Value {
    serde_json::json!({
        "red": rounded(color.r),
        "green": rounded(color.g),
        "blue": rounded(color.b),
        "alpha": rounded(color.a),
    })
}

fn main() {
    for line in io::stdin().lock().lines() {
        let line = line.expect("stdin line");
        let case: Value = serde_json::from_str(&line).expect("case json");
        let id = case["id"].as_str().expect("case id");
        let channels = case["color"].as_array().expect("color channels");
        let color = Rgba {
            r: channels[0].as_f64().expect("red") as f32,
            g: channels[1].as_f64().expect("green") as f32,
            b: channels[2].as_f64().expect("blue") as f32,
            a: channels[3].as_f64().expect("alpha") as f32,
        };
        let value = case["value"].as_f64().expect("value") as f32;
        let result = match case["op"].as_str().expect("operation") {
            "alpha" => color.alpha(value),
            "opacity" => color.opacity(value),
            other => panic!("unknown operation {other}"),
        };
        println!(
            r#"{{"id":{},"value":{}}}"#,
            serde_json::to_string(id).unwrap(),
            serde_json::to_string(&color_value(result)).unwrap()
        );
    }
}
