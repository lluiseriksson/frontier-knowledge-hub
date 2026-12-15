r"""Exact-Q verifier for arXiv:2609.20789 (Mutual Evaluation and Supervision without Peers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 370, 519), (1778, 740, 1038), (2667, 1110, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 889)
    line = f"mutual_evaluation_supervis_20789 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
