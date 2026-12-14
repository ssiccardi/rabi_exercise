# Oracle Policy

Candidate models must never receive this directory or the task's `expected_behaviors`.

Current MVP oracle types:

- **closed-form**: exact equation independently evaluated by the reviewer/harness;
- **executable**: high-accuracy reference implementation or mutation suite;
- **human-review**: rubric and evidence checklist only;
- **mixed**: executable checks plus bounded human interpretation.

An oracle is a grading aid, not proof that every aspect of an answer is correct. Each
oracle should be versioned with the benchmark and accompanied by tests for the oracle
itself before use in adjudication.

The 12-task catalog currently defines oracle policy. Full executable oracle scripts for
automatable items are the next implementation sub-step.

