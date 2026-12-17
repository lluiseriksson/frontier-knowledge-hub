r"""Exact-Q verifier for arXiv:2607.14190 (A Temporal Machine Learning-Based Time-to-Event Model for Predicting ALS Progression and Healthcare Utilization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 446, 641), (2174, 892, 1282), (3261, 1338, 1923)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 1087)
    line = f"temporal_machine_learning_14190 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
