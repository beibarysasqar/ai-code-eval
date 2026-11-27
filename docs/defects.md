# Defects

Every entry is a real failure from `results.csv` (details in `reports/<model>/pNN.xml`).
Nothing here is written without a failing test behind it.

## Types

| Type | Meaning |
|---|---|
| edge-case | an edge case from the statement is not handled (empty input, ties, bad argument) |
| logic | the algorithm itself is wrong |
| timeout | too slow: hit the 5 s test timeout or the container was killed |
| crash | an unexpected exception |
| contract | wrong function name, signature or return type |

## Entry format

```
### D01 - <model>, pNN, <failed test>
- Steps: <call with the input from the test>
- Expected: <value or exception>
- Actual: <what came back>
- Cause: <one line>
- Type: <one of the types above>
```

## Defects

None: in the run on 2026-11-28 all 15 solutions passed all tests (see `results.csv`).
