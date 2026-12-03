//! Hex color probes through the real GPUI `Rgba` deserializer.

use gpui::Rgba;
use std::io::{self, BufRead};

fn main() {
    for line in io::stdin().lock().lines() {
        let line = line.expect("stdin line");
        let (id, value) = line.split_once('\t').expect("id and value");
        let color: Rgba = serde_json::from_value(serde_json::Value::String(value.to_string()))
            .expect("valid hex color");
        let byte = |channel: f32| (channel * 255.0).round() as u8;
        println!(
            r#"{{"id":"{}","rgba":[{},{},{},{}]}}"#,
            id,
            byte(color.r),
            byte(color.g),
            byte(color.b),
            byte(color.a)
        );
    }
}
