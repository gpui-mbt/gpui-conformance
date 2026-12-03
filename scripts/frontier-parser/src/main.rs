use std::io::{self, Read};
use syn::{visit::Visit, ItemFn};

// Report source declarations, not the result of macro expansion or cfg evaluation.
// syn skips token trees (including quoted functions and macro definitions).
struct Scanner;

impl<'ast> Visit<'ast> for Scanner {
    fn visit_macro(&mut self, m: &'ast syn::Macro) {
        if m.path
            .segments
            .last()
            .is_some_and(|s| s.ident == "proptest")
        {
            // `arg in strategy` is not a Rust parameter, so syn cannot parse these
            // as ItemFn. Inspect only top-level declarations, never their bodies.
            let tokens: Vec<_> = m.tokens.clone().into_iter().collect();
            for t in tokens.windows(4) {
                if t[0].to_string() == "#"
                    && t[1].to_string() == "[test]"
                    && t[2].to_string() == "fn"
                {
                    println!("{}\t{}\tproptest!::test", t[3].span().start().line, t[3]);
                }
            }
        }
    }

    fn visit_item_fn(&mut self, f: &'ast ItemFn) {
        for attr in &f.attrs {
            let path = attr
                .path()
                .segments
                .iter()
                .map(|s| s.ident.to_string())
                .collect::<Vec<_>>()
                .join("::");
            if matches!(
                path.as_str(),
                "test" | "gpui::test" | "crate::test" | "gpui::property_test"
            ) {
                println!(
                    "{}\t{}\t{}",
                    f.sig.ident.span().start().line,
                    f.sig.ident,
                    path
                );
            }
        }
        syn::visit::visit_item_fn(self, f);
    }
}

fn main() {
    let mut input = String::new();
    io::stdin().read_to_string(&mut input).unwrap();
    Scanner.visit_file(&syn::parse_file(&input).expect("parse upstream Rust"));
}
