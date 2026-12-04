//! Background solid and opacity probes against the real GPUI color API.

use gpui::{hsla, Background, Hsla, Rgba};
use serde_json::Value;
use std::io::{self, BufRead};

fn rounded(value: f32) -> f64 {
    ((value as f64) * 1_000_000.0).round() / 1_000_000.0
}

fn hsla_value(color: Hsla) -> Value {
    serde_json::json!({
        "h": rounded(color.h),
        "s": rounded(color.s),
        "l": rounded(color.l),
        "a": rounded(color.a),
    })
}

fn main() {
    for line in io::stdin().lock().lines() {
        let line = line.expect("stdin line");
        let case: Value = serde_json::from_str(&line).expect("case json");
        let id = case["id"].as_str().expect("case id");
        let opacity = case["opacity"].as_f64().expect("opacity") as f32;
        let color = Rgba {
            r: case["color"][0].as_f64().expect("red") as f32,
            g: case["color"][1].as_f64().expect("green") as f32,
            b: case["color"][2].as_f64().expect("blue") as f32,
            a: case["color"][3].as_f64().expect("alpha") as f32,
        };
        let mut background: Background = color.into();
        let solid = background.as_solid().expect("solid background");
        let opacified = background.opacity(opacity).as_solid().expect("solid opacity");
        background = Background::from(color);
        background.opacity(0.0);
        let zero = background.opacity(0.0);
        let transparent = Background::from(hsla(0.0, 0.0, 0.0, 0.0));
        let value = serde_json::json!({
            "solid": hsla_value(solid),
            "opacity": hsla_value(opacified),
            "solid_transparent": background.is_transparent(),
            "zero_transparent": zero.is_transparent(),
            "transparent_background": transparent.is_transparent(),
        });
        println!(
            r#"{{"id":{},"value":{}}}"#,
            serde_json::to_string(id).unwrap(),
            serde_json::to_string(&value).unwrap()
        );
    }
}
