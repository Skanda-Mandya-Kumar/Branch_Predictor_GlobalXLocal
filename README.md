# Branch Predictor Global × Local

A trace-driven educational CPU frontend simulator comparing five dynamic branch direction predictors in C++17 and Python.

## Architecture
```mermaid
flowchart LR
 PC --> LHT --> LPHT --> MUX
 PC --> XOR
 GHR --> XOR --> GPHT --> MUX
 PC --> Chooser --> MUX
 MUX --> Prediction
 Resolution --> Training
 Training --> LHT
 Training --> GHR
 Training --> LPHT
 Training --> GPHT
 Training --> Chooser
```

## Counter FSM
| State | Meaning | Taken next | Not taken next |
|---|---|---|---|
| 00 | Strongly not taken | 01 | 00 |
| 01 | Weakly not taken | 10 | 00 |
| 10 | Weakly taken | 11 | 01 |
| 11 | Strongly taken | 11 | 10 |

All counters initialize to 01. Prediction precedes training. History shifts left and inserts the actual outcome.

## Algorithms
- Bimodal: PC-indexed counter.
- Local: PC-indexed history, then history-indexed shared PHT.
- Global: GHR-indexed PHT.
- Gshare: XOR of shifted PC and GHR.
- Tournament: local and Gshare components plus PC-indexed chooser; train chooser only on disagreement.

## Run C++17
Requires CMake 3.16+ and C++17 compiler.
```sh
cmake -S . -B build
cmake --build build
./build/predictor
c++ -std=c++17 cpp/test.cpp -o build/test
./build/test
```

## Run Python
Python 3.10+, standard library only.
```sh
python python/demo.py
python python/test_predictor.py
python python/evaluate.py --trace correlated --bits 8 --count 10000 --warmup 1000
```

Trace choices: loop, correlated, random. Evaluation reports measured branch count, misses and accuracy after warmup. C++ demo and Python demo use the same deterministic loop. Python metrics module additionally estimates MPKI and IPC when instruction count and penalty are supplied.

## Design tradeoffs
See [architecture](docs/design.md) and [storage budgets](docs/storage.md). History width is 1–20 bits and also controls table capacity. PC indexing assumes four-byte alignment. Aliasing is intentional. Each prediction resolves before the next; there is no speculative recovery, BTB, RAS, RTL, or cycle-accurate frontend yet. Synthetic trace accuracy is not real CPU performance. CI is configured but execution has not been independently verified.

## References
- Yeh and Patt, Alternative implementations of two-level adaptive branch prediction (1992), https://doi.org/10.1145/146628.139709
- McFarling, Combining Branch Predictors (1993), https://www.csd.uoc.gr/~hy425/2018f/lectures/reading/mcfarling.pdf
