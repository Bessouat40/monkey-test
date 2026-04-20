# Monkey Test

Technical test for MonkeyPatch : Rust implementation using [Rocket](https://rocket.rs/).

## Prerequisites

- [Rust](https://www.rust-lang.org/tools/install) (edition 2024)

## Run the API

```bash
cd monkey-test
cargo run
```

The server starts on `http://127.0.0.1:8000`.

## Run tests

```bash
cd monkey-test
cargo test
```

## Test the API

### With curl

```bash
curl -X POST http://127.0.0.1:8000/ -d "S(2, 1, E)"
curl -X POST http://127.0.0.1:8000/ -d "A(10)"
curl -X POST http://127.0.0.1:8000/ -d "G"
curl -X POST http://127.0.0.1:8000/ -d "A(1)"
curl -X POST http://127.0.0.1:8000/ -d "D"
curl -X POST http://127.0.0.1:8000/ -d "D"
curl -X POST http://127.0.0.1:8000/ -d "A(1)"
curl -X POST http://127.0.0.1:8000/ -d "D"
curl -X POST http://127.0.0.1:8000/ -d "A(2)"
```

Check the server logs for tractor position output.
