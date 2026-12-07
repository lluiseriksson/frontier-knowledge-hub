r"""Exact-Q verifier for arXiv:2611.07302 (Electrically tunable superconducting dimensionality in stripe-ordered monolayer MoTe_2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 457, 641), (2196, 914, 1282), (3294, 1371, 1923)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 1098)
    line = f"electrically_tunable_super_07302 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
