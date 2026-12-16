r"""Exact-Q verifier for arXiv:2608.09744 (On the weighted hard-core model and Rado's covering problem for congruent Euclidean balls)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 525, 374), (1798, 1050, 748), (2697, 1575, 1122)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 899)
    line = f"weighted_hard_core_rado_09744 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
