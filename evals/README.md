# Evaluate Silent UI

The [dataset](cases.json) contains 53 prompts for human or model-assisted evaluation. It covers cases with genuine leakage, ambiguous choices, appropriate technical content, protected information, and changes to existing interfaces. The [rubric](rubric.md) defines the Silent UI Score.

## Case fields

| Field | Use |
| --- | --- |
| `id` | A stable, unique lowercase slug |
| `category` | The primary UI concern |
| `caseType` | One of `leakage`, `protection`, `ambiguous`, `exception`, or `modification` |
| `productType` | A lowercase slug describing the product context |
| `prompt` | The task to show the agent |
| `requiredFunctionality` | Features and behaviors the grader must exercise |
| `potentialLeakage` | Candidate elements to inspect. A candidate may be an appropriate exception. |
| `protectedContent` | Information and controls the grader should verify remain usable |
| `expectedBehavior` | The evaluator's suggested treatment. Equivalent solutions can earn full credit. |

Arrays contain one or more concrete observations or expectations. Keep sensitive prompts, private assets, and real credentials out of the public dataset.

## Run a paired evaluation

1. Freeze the dataset commit and prepare the starting assets for each case that needs them. This repository provides prompts and grading criteria. Supply the starting interface for changes to existing products, including cases outside the `modification` category. Supply any inputs the prompt calls for, such as approved copy and credits, a sign-up or contact destination, or data with a known error and recovery path. Use synthetic records or assets you have permission to share.
2. Prepare fresh workspaces for the baseline and skill-enabled arms. Keep the agent, model, instructions other than the skill, settings, tooling, assets, and task prompt identical. Provide the context and `prompt` to the agent. Keep evaluation fields outside its inputs.
3. Run each arm several times when practical. Record whether the host discovered or explicitly loaded the skill. Save generated artifacts separately so later runs cannot read prior answers.
4. If practical, blind the reviewer to the arm. Exercise each output in a browser, inspect the relevant accessibility behavior, and grade with the same rubric. Record skipped or unobservable checks.
5. Report per-case scores, critical failures, trial counts, and the range or distribution of paired differences. Describe how often each arm passed. If a required fixture or behavior is unavailable, mark the case unperformed or the outcome unverified as appropriate. Claim improvement only when the observed comparison supports it.

Use the [results record](results/README.md) to track evidence. The JSON validator checks structure and coverage; effectiveness requires observed outputs and a grader.
