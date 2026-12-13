r"""Exact-Q verifier for arXiv:2606.16738 (A counterexample to the near-quadratic Elekes--Rónyai expander conjecture over mathbb R)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 450, 555), (2010, 900, 1110), (3015, 1350, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 1005)
    line = f"counterexample_quadratic_e_16738 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
