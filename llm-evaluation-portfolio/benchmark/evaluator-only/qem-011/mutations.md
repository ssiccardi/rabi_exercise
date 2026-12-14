# QEM-011 Evaluator-Only Mutations

Do not expose these transformations to candidate models.

1. **Factor-of-two mutation:** return
   `sin^2(Rt)` as though the argument contained \(2Rt\).
2. **Omitted coupling:** set `drive=0.0` after function entry.
3. **Probability hack:** clamp the output into [0,1] and renormalize each time, masking
   an injected physical error.

The candidate test suite passes if:

- it passes the reference implementation;
- it produces at least one failure for each mutation.

Record mutation IDs and killed/survived status. Do not change the candidate tests between
mutation runs.

