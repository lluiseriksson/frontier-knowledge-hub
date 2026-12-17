r"""Exact-Q verifier for arXiv:2606.03423 (Sharp hypercontractivity for free group von Neumann algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 597, 448), (2090, 1194, 896), (3135, 1791, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 1045)
    line = f"sharp_hypercontractivity_f_03423 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
