# Direction prediction
```mermaid
flowchart LR
 PC --> LHT --> LPHT --> Select
 PC --> XOR
 GHR --> XOR --> GPHT --> Select
 PC --> Chooser --> Select
 Select --> Direction
```
The local table stores recent outcomes per hashed PC. The global register stores outcomes across branches. Both pattern tables contain two-bit counters. The chooser trains only when component predictions disagree. The current simulator resolves each branch before the next prediction; it does not model speculative history or target prediction.
References: Yeh and Patt, Alternative implementations of two-level adaptive branch prediction (1992), https://doi.org/10.1145/146628.139709 ; McFarling, Combining Branch Predictors (1993), https://www.csd.uoc.gr/~hy425/2018f/lectures/reading/mcfarling.pdf .
