//! Linux window-decoration and refresh-rate probes against the real GPUI API.

#[cfg(any(target_os = "linux", target_os = "freebsd"))]
mod platform {
    use gpui::{refresh_interval_from_hz, WindowButton, WindowButtonLayout};
    use serde_json::{json, Value};
    use std::io::{self, BufRead};

    fn button_id(button: &WindowButton) -> &'static str {
        button.id()
    }

    fn layout_value(layout: WindowButtonLayout) -> Value {
        let left: Vec<&str> = layout.left.iter().flatten().map(button_id).collect();
        let right: Vec<&str> = layout.right.iter().flatten().map(button_id).collect();
        json!({"left": left, "right": right})
    }

    pub fn run() {
        for line in io::stdin().lock().lines() {
            let line = line.expect("stdin line");
            let case: Value = serde_json::from_str(&line).expect("case json");
            let id = case["id"].as_str().expect("case id");
            let value = match case["op"].as_str().expect("operation") {
                "parse" => {
                    let text = case["text"].as_str().expect("layout text");
                    match WindowButtonLayout::parse(text) {
                        Ok(layout) => layout_value(layout),
                        Err(_) => json!({"error": "no-valid-buttons"}),
                    }
                }
                "linux_default" => layout_value(WindowButtonLayout::linux_default()),
                "refresh" => {
                    let hertz = case["hertz"].as_f64().expect("hertz");
                    match refresh_interval_from_hz(hertz) {
                        Some(duration) => json!(duration.as_nanos() as u64),
                        None => Value::Null,
                    }
                }
                "refresh_invalid" => {
                    let hertz = match case["token"].as_str().expect("token") {
                        "zero" => 0.0,
                        "negative" => -60.0,
                        "nan" => f64::NAN,
                        "infinity" => f64::INFINITY,
                        other => panic!("unknown refresh token {other}"),
                    };
                    match refresh_interval_from_hz(hertz) {
                        Some(duration) => json!(duration.as_nanos() as u64),
                        None => Value::Null,
                    }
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
}

#[cfg(any(target_os = "linux", target_os = "freebsd"))]
fn main() {
    platform::run();
}

#[cfg(not(any(target_os = "linux", target_os = "freebsd")))]
fn main() {
    panic!("the platform-window family requires a Linux oracle host");
}
