//! Keymap resolution probes against the real GPUI keymap.

use gpui::{
    actions, Action, KeyBinding, KeyBindingMetaIndex, KeyContext, Keystroke, Keymap, NoAction,
    OperatingSystem, Unbind,
};
use serde_json::Value;
use std::io::{self, BufRead};

actions!(test_only, [ActionAlpha, ActionBeta, ActionGamma, ActionDelta]);

fn binding(value: &Value) -> KeyBinding {
    let keystrokes: &'static str = Box::leak(
        value["keystrokes"]
            .as_str()
            .expect("keystrokes")
            .to_string()
            .into_boxed_str(),
    );
    let action = value["action"].as_str().expect("action");
    let context: Option<&'static str> = value["context"].as_str().map(|text| {
        Box::leak(text.to_string().into_boxed_str()) as &'static str
    });
    let definition = match action {
        "ActionAlpha" => KeyBinding::new(keystrokes, ActionAlpha {}, context),
        "ActionBeta" => KeyBinding::new(keystrokes, ActionBeta {}, context),
        "ActionGamma" => KeyBinding::new(keystrokes, ActionGamma {}, context),
        "ActionDelta" => KeyBinding::new(keystrokes, ActionDelta {}, context),
        "NoAction" => KeyBinding::new(keystrokes, NoAction {}, context),
        other if other.starts_with("Unbind(") => {
            let target = other
                .strip_prefix("Unbind(")
                .and_then(|rest| rest.strip_suffix(')'))
                .expect("unbind target");
            KeyBinding::new(keystrokes, Unbind(format!("test_only::{target}").into()), context)
        }
        other => panic!("unknown action {other}"),
    };
    match value["meta"].as_u64() {
        Some(meta) => definition.with_meta(KeyBindingMetaIndex(meta as u32)),
        None => definition,
    }
}

fn action_object(label: &str) -> Box<dyn Action> {
    match label {
        "ActionAlpha" => Box::new(ActionAlpha {}),
        "ActionBeta" => Box::new(ActionBeta {}),
        "ActionGamma" => Box::new(ActionGamma {}),
        "ActionDelta" => Box::new(ActionDelta {}),
        "NoAction" => Box::new(NoAction {}),
        other => panic!("unknown action {other}"),
    }
}

fn short_name(name: &str) -> String {
    name.rsplit("::").next().unwrap_or(name).to_string()
}

fn main() {
    for line in io::stdin().lock().lines() {
        let line = line.expect("stdin line");
        let case: Value = serde_json::from_str(&line).expect("case json");
        let id = case["id"].as_str().expect("case id");
        let bindings = case["bindings"].as_array().expect("bindings");
        let mut keymap = Keymap::default();
        let parsed: Vec<KeyBinding> = bindings.iter().map(binding).collect();
        keymap.add_bindings(parsed);
        let mut values = Vec::new();
        for query in case["queries"].as_array().expect("queries") {
            if query["op"].as_str() == Some("possible_next") {
                let typed: Vec<Keystroke> = query["input"]
                    .as_str()
                    .expect("input")
                    .split_whitespace()
                    .map(|source| {
                        Keystroke::parse_with_os(source, OperatingSystem::Mac)
                            .expect("valid keystroke")
                    })
                    .collect();
                let contexts: Vec<KeyContext> = query["contexts"]
                    .as_array()
                    .expect("contexts")
                    .iter()
                    .map(|text| {
                        KeyContext::parse(text.as_str().expect("context"))
                            .expect("valid context")
                    })
                    .collect();
                let bindings: Vec<(String, String)> = keymap
                    .possible_next_bindings_for_input(&typed, &contexts)
                    .iter()
                    .map(|binding| {
                        let text = binding
                            .keystrokes()
                            .iter()
                            .map(|keystroke| {
                                keystroke.inner().unparse(OperatingSystem::Mac)
                            })
                            .collect::<Vec<_>>()
                            .join(" ");
                        (text, short_name(binding.action().name()))
                    })
                    .collect();
                values.push(serde_json::json!({"bindings": bindings}));
                continue;
            }
            if query["op"].as_str() == Some("action") {
                let action = action_object(query["action"].as_str().expect("action"));
                let keystrokes: Vec<String> = keymap
                    .bindings_for_action(&*action)
                    .map(|binding| {
                        binding
                            .keystrokes()
                            .iter()
                            .map(|keystroke| keystroke.inner().unparse(OperatingSystem::Mac))
                            .collect::<Vec<_>>()
                            .join(" ")
                    })
                    .collect();
                values.push(serde_json::json!({"keystrokes": keystrokes}));
                continue;
            }
            let input: Vec<Keystroke> = query["input"]
                .as_str()
                .expect("input")
                .split_whitespace()
                .map(|source| {
                    Keystroke::parse_with_os(source, OperatingSystem::Mac)
                        .expect("valid keystroke")
                })
                .collect();
            let contexts: Vec<KeyContext> = query["contexts"]
                .as_array()
                .expect("contexts")
                .iter()
                .map(|text| KeyContext::parse(text.as_str().expect("context")).expect("valid context"))
                .collect();
            let (matches, pending) = keymap.bindings_for_input(&input, &contexts);
            let actions: Vec<String> = matches
                .iter()
                .map(|binding| short_name(binding.action().name()))
                .collect();
            values.push(serde_json::json!({"actions": actions, "pending": pending}));
        }
        println!(
            r#"{{"id":{},"value":{}}}"#,
            serde_json::to_string(id).unwrap(),
            serde_json::to_string(&values).unwrap()
        );
    }
}
