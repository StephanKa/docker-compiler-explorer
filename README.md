# docker-compiler-explorer

[![Docker Build Compiler Explorer](https://github.com/StephanKa/docker-compiler-explorer/actions/workflows/build.yaml/badge.svg?branch=main)](https://github.com/StephanKa/docker-compiler-explorer/actions/workflows/build.yaml)

## Usage

```bash
git clone https://github.com/StephanKa/docker-compiler-explorer
cd docker-compiler-explorer
uv venv
uv pip install -r requirements.txt
uv run python3 scripts/generator.py
docker-compose up -d
```

> [uv](https://docs.astral.sh/uv/) must be installed. If not, install it first:
> ```bash
> # macOS / Linux
> curl -LsSf https://astral.sh/uv/install.sh | sh
> # Windows
> powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
> ```

## Compiler Explorer source

Set `compiler_explorer.url` in `config/configuration.yml` to use a fork. Set `compiler_explorer.branch` to select a branch; leave it empty to use the repository's default branch.

## Compiler & Version

| Compiler | Version |
|----------|---------|
| Clang | 17<br/>18<br/>19<br/>21<br/>22<br/>23 |
| Gcc | 14<br/>15<br/>16 |

## Libraries

| Library | Version | Type | Description |
|----------|---------|-----|-----|
| [ FMT ](https://github.com/fmtlib/fmt.git) | 12.2.1 | static | A modern formatting library |
| [ Boost SML ](https://github.com/boost-ext/sml.git) | v1.2.0 | header-only | A modern state machine library |
| [ Catch2 ](https://github.com/catchorg/Catch2.git) | v3.16.1 | header-only | A modern unit test framework |
| [ CTRE ](https://github.com/hanickadot/compile-time-regular-expressions.git) | v3.11.0 | header-only | Compile-time regular expressions |
| [ expected_lite ](https://github.com/martinmoene/expected-lite.git) | v0.10.0 | header-only | expected_lite |
| [ googletest ](https://github.com/google/googletest.git) | v1.18.0 | header-only | Googletest unit test framework |
| [ hfsm2 ](https://github.com/andrew-gresyk/HFSM2.git) | 2.12.1 | header-only | Hierarchy Finite State Machine |
| [ nlohman JSON ](https://github.com/nlohmann/json.git) | v3.12.0 | header-only | Modern C++ JSON |
| [ spdlog ](https://github.com/gabime/spdlog.git) | v1.17.0 | header-only | Modern logger using fmt library |
| [ benchmark ](https://github.com/google/benchmark.git) | v1.10.0 | static | A library to benchmark code snippets, similar to unit tests. |
| [ cthash ](https://github.com/hanickadot/cthash.git) | main | header-only | This library is constexpr implementation of SHA-2, SHA-3, and xxhash family of hashes. |
| [ magicenum ](https://github.com/Neargye/magic_enum.git) | v0.10.0 | header-only | Header-only C++17 library provides static reflection for enums, work with any enum type without any macro or boilerplate code. |
| [ spy ](https://github.com/jfalcou/spy.git) | 4.0.0 | header-only | Detection and versioning of operating systems, compilers, architecture and other element are traditionally done using preprocessor macros. |
| [ expected ](https://github.com/TartanLlama/expected.git) | v1.3.1 | header-only | Single header implementation of std::expected with functional-style extensions. |

## Tools

| Name | Version |
|----------|---------|
| iwyu | 23 |
| cmake | 4.5.2 |
| cppcheck | Ubuntu apt package |
| llvm-mca | 23 |

## Analysis presets

Cppcheck and LLVM MCA are available in the tools menu. The latest GCC and Clang entries also have optimization-remarks and AddressSanitizer, UndefinedBehaviorSanitizer, and ThreadSanitizer presets. Optimization remarks appear in the compiler output; sanitizer presets are intended for running the compiled program.

## To-Do