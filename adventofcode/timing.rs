use std::time::Instant;

pub fn time_solution<T>(func: impl FnOnce(&str) -> T, data: &str) -> T {
    let start = Instant::now();
    let result = func(data);
    let elapsed = start.elapsed();
    println!("Time taken: {:.6} ms", elapsed.as_secs_f64() * 1_000.0);
    result
}
