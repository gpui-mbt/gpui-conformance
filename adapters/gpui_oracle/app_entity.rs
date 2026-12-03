//! Entity lifecycle probes through the real GPUI `TestApp`.

use gpui::{Entity, TestApp};
use std::io::{self, BufRead};

struct Counter {
    count: i32,
}

fn quote(value: &str) -> String {
    format!("\"{}\"", value.replace('\\', "\\\\").replace('"', "\\\""))
}

fn main() {
    let mut app = TestApp::new();
    let mut entity: Option<Entity<Counter>> = None;
    for line in io::stdin().lock().lines() {
        let line = line.expect("stdin line");
        let (id, op) = line.split_once('\t').expect("id and operation");
        let output = match op {
            "create" => {
                let created = app.new_entity(|_| Counter { count: 42 });
                let live = app.read_entity(&created, |_, _| true);
                entity = Some(created);
                format!(r#"{{"id":{},"live":{}}}"#, quote(id), live)
            }
            "read" => {
                let count = app.read_entity(entity.as_ref().expect("entity"), |c, _| c.count);
                format!(r#"{{"id":{},"count":{}}}"#, quote(id), count)
            }
            "update" => {
                app.update_entity(entity.as_ref().expect("entity"), |c, _| {
                    c.count += 1;
                });
                let count = app.read_entity(entity.as_ref().expect("entity"), |c, _| c.count);
                format!(r#"{{"id":{},"count":{}}}"#, quote(id), count)
            }
            other => panic!("unknown operation: {other}"),
        };
        println!("{output}");
    }
}
