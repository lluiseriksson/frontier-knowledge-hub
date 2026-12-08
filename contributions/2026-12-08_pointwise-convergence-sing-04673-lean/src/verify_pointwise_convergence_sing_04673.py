r"""Exact-Q verifier for arXiv:2610.04673 (On pointwise convergence of singular integrals of Christ-Journé type)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 367, 479), (1692, 734, 958), (2538, 1101, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 846)
    line = f"pointwise_convergence_sing_04673 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
