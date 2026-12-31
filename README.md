![unit tests](https://github.com/cogu/bstr/workflows/unit%20tests/badge.svg)
[![Documentation Status](https://readthedocs.org/projects/bstr/badge/?version=latest)](https://bstr.readthedocs.io/en/latest/?badge=latest)

# bstr

Bounded string library for the C programming language.

Online documentation and API reference: **[bstr.readthedocs.io](https://bstr.readthedocs.io/en/latest/)**

## What is it?

Some programming languages have a data type called a *view*, which allows data to be referenced without copying it. The bstr library provides a portable *string view* for C-based projects.

This library defines a bounded string, or bstr, as any sequence of bytes between two pointers (`begin` and `end`).

Bounded strings do not have a null character at the end, unlike C strings.
The `begin` pointer points to the first byte in the string, while `end` points to the first byte after the string.
The length of the string can be calculated using pointer arithmetic:

```c
uint32_t len = (uint32_t) (end - begin);
```

## Where is it used?

* [cogu/dtl_json](https://github.com/cogu/dtl_json)
* [cogu/c-apx](https://github.com/cogu/c-apx)

This repository is used as a submodule by the top-level [cogu/c-apx](https://github.com/cogu/c-apx) project.

## Dependencies

* [cogu/adt](https://github.com/cogu/adt)
* [cogu/cutil](https://github.com/cogu/cutil)

The unit test build assumes that the repositories are cloned separately as siblings in a common directory:

* adt
* bstr (this repo)
* cutil

**Git Example**

```bash
cd ~
mkdir repo && cd repo
git clone https://github.com/cogu/adt.git
git clone https://github.com/cogu/bstr.git
git clone https://github.com/cogu/cutil.git
cd bstr
```


## Building with CMake

First, clone this repository and its dependencies into a common directory (such as `~/repo`), as shown above. Alternatively, the repositories can be submodules of a top-level project, as in [cogu/c-apx](https://github.com/cogu/c-apx).

On Windows, use a Native Tools Command Prompt from your Visual Studio installation. It includes a CMake binary that selects the appropriate compiler version by default.


### Using CMake Presets (Clang + Ninja)

The presets use `cmake/clang-toolchain.cmake` to auto-detect Clang (`clang-22`, `clang-21`, or `clang`) and the matching `clang-tidy` version. Pass `-DBSTR_CLANG_VERSION=21` (or `22`) to pin a specific major version.

```bash
# Run unit tests
cmake --preset clang-test && cmake --build --preset clang-test && ctest --preset clang-test

# Pin a specific Clang version (for example: Clang 21)
cmake --preset clang-test -DBSTR_CLANG_VERSION=21

# Address and Undefined Behavior Sanitizers (ASan + UBSan)
cmake --preset clang-asan && cmake --build --preset clang-asan && ctest --preset clang-asan

# Static Analysis
cmake --preset clang-tidy && cmake --build --preset clang-tidy
```

### Manual CMake Workflows (Linux and Windows)

For Windows, use a "Native tools command prompt" from your Visual Studio installation. It comes with a cmake binary that by default chooses the appropriate compiler version.

#### Running unit tests

Configure:

```sh
cmake -S . -B build-test -GNinja -DUNIT_TEST=ON
```

Build:

```sh
cmake --build build-test
```

Run test cases:

```sh
ctest --test-dir build-test --output-on-failure
```

### CMake Options

| CMake Option | Usage | Default | Description |
|---|---|---|---|
| `UNIT_TEST` | `-DUNIT_TEST=ON` | `OFF` | Enables building the unit test executable (`bstr_unit`) |
| `BSTR_NO_HEAP` | `-DBSTR_NO_HEAP=ON` | `OFF` | Disable heap-allocating helpers and `adt` dependency (zero-heap mode) |
| `BSTR_SANITIZERS` | `-DBSTR_SANITIZERS=address,undefined` | `""` | Enables compiler sanitizers (GCC or Clang) |
| `BSTR_CLANG_VERSION` | `-DBSTR_CLANG_VERSION=21` | `""` | Pin Clang/clang-tidy major version (toolchain) |
| `BSTR_ENABLE_CLANG_TIDY` | `-DBSTR_ENABLE_CLANG_TIDY=ON` | `OFF` | Enables clang-tidy static analysis |
| `ENABLE_MSVC_ANALYZE` | `-DENABLE_MSVC_ANALYZE=ON` | `OFF` | Enables MSVC static code analysis (`/analyze`) |