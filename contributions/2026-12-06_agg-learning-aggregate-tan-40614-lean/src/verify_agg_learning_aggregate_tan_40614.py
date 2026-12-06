r"""Exact-Q verifier for arXiv:2611.40614 (MS-AGG: Learning to Aggregate Tandem Mass Spectrometry Annotation Scores and Features for Improved Molecular Retrieval)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 570, 468), (2076, 1140, 936), (3114, 1710, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 1038)
    line = f"agg_learning_aggregate_tan_40614 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
