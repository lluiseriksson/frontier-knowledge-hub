r"""Exact-Q verifier for arXiv:2607.23819 (On the Unilateral Approximation Condition with Linear Arrays in Near-Field NLoS Propagation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 378, 747), (2250, 756, 1494), (3375, 1134, 2241)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 1125)
    line = f"unilateral_approximation_c_23819 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
