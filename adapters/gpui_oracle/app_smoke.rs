//! Exercises the real GPUI app runtime through `TestAppContext`.

use gpui::{App, AppContext, Entity, EventEmitter, TestAppContext};

struct Model {
    notifications: usize,
}

struct Ping;

impl EventEmitter<Ping> for Model {}

fn main() {
    let mut cx = TestAppContext::single();
    let model: Entity<Model> = cx.new(|_| Model { notifications: 0 });
    let observed = std::rc::Rc::new(std::cell::Cell::new(0usize));
    let counter = observed.clone();
    let _subscription = cx.update(|cx| {
        cx.subscribe(&model, move |_: Entity<Model>, _: &Ping, _: &mut App| {
            counter.set(counter.get() + 1);
        })
    });
    cx.update(|cx| {
        model.update(cx, |model, cx| {
            model.notifications += 1;
            cx.notify();
        });
        model.update(cx, |_, cx| cx.emit(Ping));
    });
    cx.run_until_parked();
    println!(
        "entities=1 notifications={} observed={}",
        cx.read(|cx| model.read(cx).notifications),
        observed.get()
    );
}
