//! Key-context parsing and evaluation probes against the real GPUI API.

use gpui::{KeyBindingContextPredicate, KeyContext};
use serde_json::Value;
use std::io::{self, BufRead};

fn contexts(value: &Value) -> Vec<KeyContext> {
    value
        .as_array()
        .expect("contexts array")
        .iter()
        .map(|entry| KeyContext::parse(entry.as_str().expect("context string")).expect("valid context"))
        .collect()
}

fn main() {
    for line in io::stdin().lock().lines() {
        let line = line.expect("stdin line");
        let case: Value = serde_json::from_str(&line).expect("case json");
        let id = case["id"].as_str().expect("case id");
        let value = match case["op"].as_str().expect("case operation") {
            "parse_predicate" => {
                let expression = case["expr"].as_str().expect("expression");
                match KeyBindingContextPredicate::parse(expression) {
                    Ok(predicate) => Value::String(predicate.to_string()),
                    Err(error) => Value::String(format!("error:{error}")),
                }
            }
            "parse_context" => {
                let text = case["text"].as_str().expect("context text");
                let context = KeyContext::parse(text).expect("valid context");
                Value::String(format!("{context:?}"))
            }
            "eval" => {
                let predicate = KeyBindingContextPredicate::parse(
                    case["expr"].as_str().expect("expression"),
                )
                .expect("valid predicate");
                Value::Bool(predicate.eval(&contexts(&case["contexts"])))
            }
            "superset" => {
                let left = KeyBindingContextPredicate::parse(
                    case["a"].as_str().expect("left predicate"),
                )
                .expect("valid left predicate");
                let right = KeyBindingContextPredicate::parse(
                    case["b"].as_str().expect("right predicate"),
                )
                .expect("valid right predicate");
                Value::Bool(left.is_superset(&right))
            }
            other => panic!("unknown operation {other}"),
        };
        println!(r#"{{"id":{},"value":{}}}"#, serde_json::to_string(id).unwrap(), value);
    }
}
