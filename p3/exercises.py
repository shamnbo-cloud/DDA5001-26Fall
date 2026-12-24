"""Complete the two analysis functions. Each receives already validated input."""


def group_signal(groups):
    """Count all_correct, all_wrong and mixed groups for each training step.

    groups maps (step, question_id) to the binary correctness rewards for that group.
    Return a dict keyed by step. Each value has the three count fields above,
    including zero counts. Count each group once.
    """
    counts = {}
    for (step, question_id), rewards in groups.items():
        step_counts = counts.setdefault(
            step, {"all_correct": 0, "all_wrong": 0, "mixed": 0}
        )
        correct = sum(rewards)
        if correct == len(rewards):
            category = "all_correct"
        elif correct == 0:
            category = "all_wrong"
        else:
            category = "mixed"
        step_counts[category] += 1
    return counts


def coverage_transitions(base, grpo):
    """Count retained, gained, lost and neither at the observed eight-draw budget.

    Both inputs map the same question IDs to counts of passing draws. Return
    a dict with all four fields. Also return gained_ids and lost_ids as sorted
    lists to help locate the corresponding rollouts.
    """
    result = {
        "retained": 0, "gained": 0, "lost": 0, "neither": 0,
        "gained_ids": [], "lost_ids": [],
    }
    for question_id, original_correct in base.items():
        before = original_correct > 0
        after = grpo[question_id] > 0
        if before and after:
            category = "retained"
        elif after:
            category = "gained"
        elif before:
            category = "lost"
        else:
            category = "neither"
        result[category] += 1
        if category in ("gained", "lost"):
            result[category + "_ids"].append(question_id)
    result["gained_ids"].sort()
    result["lost_ids"].sort()
    return result
