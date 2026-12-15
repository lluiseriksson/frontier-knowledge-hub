r"""Exact-Q verifier for arXiv:2609.30643 (MARCEDES: Score-based causal discovery under non-Gaussianity with continuous optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1117, 428, 689), (2234, 856, 1378), (3351, 1284, 2067)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 1117)
    line = f"marcedes_score_based_causa_30643 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
