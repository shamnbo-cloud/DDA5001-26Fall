"""Verify archived report metrics and export selected evidence using stdlib only.

Run inside the extracted submission: python3 report_audit.py
Or: python3 report_audit.py --run report_work/booking-run --analysis report_work/analysis.json
"""
import argparse
import csv
import json
from pathlib import Path
from analyze_results import read_questions
from analysis_exercises import math_by_level, ifeval_transitions
from pass_rates import summarize


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', type=Path, default=Path('booking-run'))
    parser.add_argument('--analysis', type=Path, default=Path('analysis.json'))
    parser.add_argument('--out', type=Path, default=Path('report_evidence.json'))
    args = parser.parse_args()
    scores = args.run / 'scores'
    load = lambda path: [json.loads(line) for line in path.read_text().splitlines() if line.strip()]
    math = read_questions(scores, 'math', 500)
    ifeval = read_questions(scores, 'ifeval', 541)
    computed = {'math_by_level': math_by_level(math), 'ifeval_transitions': ifeval_transitions(ifeval)}
    assert json.loads(json.dumps(computed)) == json.loads(args.analysis.read_text()), 'Analysis mismatch'
    for row in csv.DictReader((scores / 'summary.csv').open(newline='')):
        actual = summarize(load(scores / f"{row['variant']}-{row['benchmark']}.jsonl"), int(row['questions']))
        for metric in ('pass@1', 'pass@2', 'pass@4'):
            assert abs(actual[metric] - float(row[metric])) < 1e-12, (row, metric)
    levels = computed['math_by_level']
    assert sum(v['questions'] for v in levels.values()) == 500
    for v in levels.values():
        assert v['sft_wins'] + v['opd_wins'] + v['ties'] == v['questions']
    for v in computed['ifeval_transitions'].values():
        assert sum(v.values()) == 541
    summaries = {a: json.loads((args.run / a / 'summary.json').read_text()) for a in ('sft','opd')}
    assert summaries['sft']['panel_sha256'] == summaries['opd']['panel_sha256']
    training_id = 'ff70f3ea5742efdcf95582e1263288256e6aeef9e8be463861f8d5cfac2a0fdb'
    rollouts = load(args.run / 'opd/rollouts.jsonl')
    panel = load(args.run / 'data/math-panel.jsonl')
    assert len(rollouts) == len(panel) == 160
    assert {r['id'] for r in rollouts} == {r['id'] for r in panel}
    evidence = {'analysis': computed, 'training_teacher': next({k:v for k,v in r.items() if k != 'response_ids'} for r in panel if r['id']==training_id),
                'training_rollout': next(r for r in rollouts if r['id']==training_id), 'cases': {}}
    for benchmark, ids in [('math', ['test/number_theory/737.json','test/number_theory/516.json']), ('ifeval', [1262])]:
        for arm in ('original','sft','opd'):
            evidence['cases'][f'{arm}-{benchmark}'] = [r for r in load(scores/f'{arm}-{benchmark}.jsonl') if r['id'] in ids]
    args.out.write_text(json.dumps(evidence, indent=2, ensure_ascii=False)+'\n')
    print('PASS: all 8 summary rows, paired protocols, by-level partitions, transitions and report evidence.')


if __name__ == '__main__':
    main()
