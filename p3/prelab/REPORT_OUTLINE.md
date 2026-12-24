# Part III: Reasoning and GRPO — report outline

Preparation only. Replace every TODO with evidence from the group's completed run.
Main content: at most two pages; references and appendix: at most two additional pages total.

Group / members: TODO

## 1. Which training questions provide a learning signal?

Setup: Qwen3-4B-Instruct-2507; one GRPO LoRA run; 128 DeepScaleR questions,
one epoch, four binary-reward rollouts per question; KL coefficient 0.001.
Confirm the actual run configuration before reporting it.

| Group type | Count | Proportion |
| --- | ---: | ---: |
| All correct | TODO | TODO |
| All wrong | TODO | TODO |
| Mixed | TODO | TODO |

Source: analysis.json groups_total / group_fractions / groups_by_step.
Counts should sum to 128 groups for the complete classroom run.

- Mixed example: step TODO, question ID TODO, rewards TODO. Inspect its generated solutions.
- Uniform example: step TODO, question ID TODO, rewards TODO. Inspect its generated solutions.
- Explain A_i = (r_i - mean(r)) / (sd(r) + epsilon). Mixed groups give positive
  and negative relative advantages; uniform groups give zero correctness advantage.
  The KL term can still affect updates. Do not assume the hardest questions provide the strongest signal.

## 2. Reliability and observed coverage

Fill the following with the designated paired original and this run's GRPO results,
using all eight responses for each pass@k estimate. Multiply JSON rates by 100 for percentages.

| Benchmark | Original pass@1/4/8 (%) | GRPO pass@1/4/8 (%) | Change (percentage points) |
| --- | --- | --- | --- |
| MATH-500 | TODO | TODO | TODO |
| AIME 2024–2026 pooled | TODO | TODO | TODO |

| Benchmark | Retained | Gained | Lost | Neither |
| --- | ---: | ---: | ---: | ---: |
| MATH-500 | TODO | TODO | TODO | TODO |
| AIME pooled | TODO | TODO | TODO | TODO |

Source: benchmarks.*.original / grpo / observed_eight_draw_transitions.
Four coverage counts sum to 500 and 90 respectively. Gained/lost means crossing
the zero-correct threshold, not simply increasing/decreasing the number correct.

Case: benchmark TODO, ID TODO, original correct-draw count TODO/8, GRPO TODO/8,
draw number(s) TODO. Select a gained/lost case, or a retained case whose correct count changed.
Read both solutions and explain the observed change before attributing it to better reasoning.

For context only, the five original-model inference runs have mean ± sample SD:

| Benchmark | pass@1 (%) | pass@4 (%) | pass@8 (%) |
| --- | ---: | ---: | ---: |
| MATH-500 | 87.39 ± 0.25 | 92.32 ± 0.36 | 93.76 ± 0.41 |
| AIME pooled | 30.50 ± 0.75 | 41.36 ± 0.85 | 45.78 ± 0.93 |

Discuss observed changes alongside this sampling variability; these SDs do not
estimate GRPO training variability or establish statistical significance.
Training variability requires repeated training runs. Limit coverage claims to this
checkpoint, benchmark, eight draws, verifier, and 4,096-token evaluation limit.

## 3. When is training worth the compute?

| Benchmark | Original pass@8 | GRPO pass@1 | Original k=8 tokens / seconds | GRPO k=1 tokens / seconds |
| --- | ---: | ---: | --- | --- |
| MATH-500 | TODO | TODO | TODO | TODO |
| AIME pooled | TODO | TODO | TODO | TODO |

Sources: benchmarks.*.inference_cost.original_k8 and grpo_k1.
One-time training seconds: TODO (training.training_seconds).
Both pass rates are estimated using all eight scored responses per question.
Only cost uses all eight original responses versus GRPO draw=0; do not replace
GRPO pass@1 with the accuracy of draw=0 alone.

Discuss quality separately from cost. Batch generation time excludes initialization,
warm-up, merging, and grading; it is not direct per-user online latency.
For an approximate workload comparison, use T_train + N*t_grpo versus N*t_original,
where each t is measured generation seconds divided by the same benchmark's question count.
Only if t_original > t_grpo is the time break-even N approximately
T_train / (t_original - t_grpo); state assumptions and the quality difference.

Explain how a real application without reference answers might select a response
(e.g. normalized-answer voting or an independent verifier), and the limitations.
Pass@8 itself uses the reference answer to diagnose whether any draw succeeded;
it is not a deployable answer-selection rule. Relate small-k and large-k results to
handbook Section 2.4 and its cited work.

## Difficulties and contributions

Actual difficulties and solutions: TODO (do not invent).
Each member's contribution: TODO. Every member must understand the code and findings.

## References / optional appendix

Cite the course handbook and the papers it identifies as appropriate. Keep concise
trajectory excerpts with explicit step/ID/draw labels if needed. Use only actual run evidence.
