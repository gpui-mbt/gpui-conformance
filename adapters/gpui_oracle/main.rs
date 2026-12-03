//! Pinned GPUI oracle probes, compiled against the real gpui crate.
//!
//! Input is tab-separated on stdin: `<id>\t<arguments...>`. The family is
//! selected on the command line. Output is one JSON object per line.

use gpui::{Bounds, Point, Pixels, Size, px};
use std::io::{self, BufRead};

fn bounds(values: &[f64]) -> Bounds<f64> {
    Bounds {
        origin: Point {
            x: values[0],
            y: values[1],
        },
        size: Size {
            width: values[2],
            height: values[3],
        },
    }
}

fn array(bounds: &Bounds<f64>) -> String {
    format!(
        "[{:?},{:?},{:?},{:?}]",
        bounds.origin.x, bounds.origin.y, bounds.size.width, bounds.size.height
    )
}

fn pixels(value: &str) -> Pixels {
    match value {
        "f32::MAX" => px(f32::MAX),
        "f32::MIN" => px(f32::MIN),
        "INFINITY" => px(f32::INFINITY),
        "NEG_INFINITY" => px(f32::NEG_INFINITY),
        "NAN" => px(f32::NAN),
        other => px(other.parse().expect("finite pixel literal")),
    }
}

fn quote(value: &str) -> String {
    format!("\"{}\"", value.replace('\\', "\\\\").replace('"', "\\\""))
}

fn main() {
    let family = std::env::args().nth(1).expect("family argument");
    for line in io::stdin().lock().lines() {
        let line = line.expect("stdin line");
        let (id, values) = line.split_once('\t').expect("id and arguments");
        let output = match family.as_str() {
            "bounds-intersects" => {
                let v: Vec<f64> = values
                    .split_ascii_whitespace()
                    .map(|n| n.parse().expect("coordinate"))
                    .collect();
                format!(
                    r#"{{"id":{},"intersects":{}}}"#,
                    quote(&id),
                    bounds(&v[..4]).intersects(&bounds(&v[4..]))
                )
            }
            "bounds-join" => {
                let v: Vec<f64> = values
                    .split_ascii_whitespace()
                    .map(|n| n.parse().expect("coordinate"))
                    .collect();
                let a = bounds(&v[..4]);
                let b = bounds(&v[4..]);
                format!(
                    r#"{{"id":{},"join":{},"union":{}}}"#,
                    quote(&id),
                    array(&a.join(&b)),
                    array(&a.union(&b))
                )
            }
            "bounds-contains" => {
                let v: Vec<f64> = values
                    .split_ascii_whitespace()
                    .map(|n| n.parse().expect("coordinate"))
                    .collect();
                format!(
                    r#"{{"id":{},"contains":{}}}"#,
                    quote(&id),
                    bounds(&v[..4]).contains(&Point {
                        x: v[4],
                        y: v[5]
                    })
                )
            }
            "pixels-to-i32" => format!(
                r#"{{"id":{},"i32":{}}}"#,
                quote(&id),
                pixels(values).to_i32()
            ),
            other => panic!("unknown family: {other}"),
        };
        println!("{output}");
    }
}
