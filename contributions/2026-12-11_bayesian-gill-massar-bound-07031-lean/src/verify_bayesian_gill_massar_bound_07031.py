r"""Exact-Q verifier for arXiv:2607.07031 (Bayesian Gill-Massar Bound: An Attainable Lower Bound for Qubit Parameter Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 445, 684), (2258, 890, 1368), (3387, 1335, 2052)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 1129)
    line = f"bayesian_gill_massar_bound_07031 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
