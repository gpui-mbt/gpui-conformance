//! Background solid and gradient probes against the real GPUI color API.

use gpui::{hsla, linear_color_stop, linear_gradient, rgba, Background, Hsla, Rgba};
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

fn rgba_from(value: &Value) -> Rgba {
    Rgba {
        r: value[0].as_f64().expect("red") as f32,
        g: value[1].as_f64().expect("green") as f32,
        b: value[2].as_f64().expect("blue") as f32,
        a: value[3].as_f64().expect("alpha") as f32,
    }
}

fn main() {
    for line in io::stdin().lock().lines() {
        let line = line.expect("stdin line");
        let case: Value = serde_json::from_str(&line).expect("case json");
        let id = case["id"].as_str().expect("case id");
        let op = case["op"].as_str().expect("case op");
        let value = if op == "solid" {
            let color = rgba_from(&case["color"]);
            let opacity = case["opacity"].as_f64().expect("opacity") as f32;
            let mut background: Background = color.into();
            let solid = background.as_solid().expect("solid background");
            let opacified = background.opacity(opacity).as_solid().expect("solid opacity");
            background = Background::from(color);
            let zero = background.opacity(0.0);
            let transparent = Background::from(hsla(0.0, 0.0, 0.0, 0.0));
            serde_json::json!({
                "solid": hsla_value(solid),
                "opacity": hsla_value(opacified),
                "solid_transparent": background.is_transparent(),
                "zero_transparent": zero.is_transparent(),
                "transparent_background": transparent.is_transparent(),
            })
        } else {
            let from = rgba(0xff0099ff);
            let to = rgba(0x00ff99ff);
            let background = linear_gradient(
                90.0,
                linear_color_stop(from, 0.0),
                linear_color_stop(to, 1.0),
            );
            let serialized = serde_json::to_value(&background).expect("serialize gradient");
            let from_hsla: Hsla = from.into();
            let to_hsla: Hsla = to.into();
            serde_json::json!({
                "tag_ok": serialized["tag"] == "LinearGradient",
                "from": hsla_value(from_hsla),
                "to": hsla_value(to_hsla),
                "opacity_from": hsla_value(from_hsla.opacity(0.5)),
                "opacity_to": hsla_value(to_hsla.opacity(0.5)),
                "transparent": background.is_transparent(),
                "zero_transparent": background.opacity(0.0).is_transparent(),
            })
        };
        println!(
            r#"{{"id":{},"value":{}}}"#,
            serde_json::to_string(id).unwrap(),
            serde_json::to_string(&value).unwrap()
        );
    }
}
