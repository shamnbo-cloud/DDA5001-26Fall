"""Two guided comparisons on paired evaluation records."""


def math_by_level(questions):
    """Group math questions by difficulty.

    Each question has a level and correct_draws for original, teacher, sft and opd.
    Return a dict keyed by the levels present. Each value contains questions,
    pass_at_1 (a dict of fractions for all four arms), sft_wins, opd_wins and ties.
    Count a question in sft_wins or opd_wins when that method has more correct draws.
    """
    # TODO 1: group questions by level. Aggregate scores and compare the two
    # adapters on each question before counting wins and ties.
    arms = ("original", "teacher", "sft", "opd")
    by_level = {}
    for question in questions:
        stats = by_level.setdefault(question["level"], {
            "questions": 0,
            "pass_at_1": {arm: 0 for arm in arms},
            "sft_wins": 0,
            "opd_wins": 0,
            "ties": 0,
        })
        stats["questions"] += 1
        correct = question["correct_draws"]
        for arm in arms:
            stats["pass_at_1"][arm] += correct[arm]
        if correct["sft"] > correct["opd"]:
            stats["sft_wins"] += 1
        elif correct["opd"] > correct["sft"]:
            stats["opd_wins"] += 1
        else:
            stats["ties"] += 1

    for stats in by_level.values():
        # Every question has four sampled responses; pass@1 averages c / 4.
        for arm in arms:
            stats["pass_at_1"][arm] /= 4 * stats["questions"]
    return by_level


def ifeval_transitions(questions):
    """Compare each adapter with the original student at the pass@4 threshold.

    Return a dict keyed by sft and opd. For each adapter, count retained
    (pass to pass), lost (pass to fail), gained (fail to pass) and
    still_failing (fail to fail). A question passes if at least one draw succeeds.
    """
    # TODO 2: classify each question for each adapter. Each question belongs
    # to exactly one category, even if several of its draws pass.
    transitions = {
        arm: {key: 0 for key in ("retained", "lost", "gained", "still_failing")}
        for arm in ("sft", "opd")
    }
    for question in questions:
        correct = question["correct_draws"]
        original_passes = correct["original"] > 0
        for arm in transitions:
            adapter_passes = correct[arm] > 0
            if original_passes:
                category = "retained" if adapter_passes else "lost"
            else:
                category = "gained" if adapter_passes else "still_failing"
            transitions[arm][category] += 1
    return transitions
