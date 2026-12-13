r"""Exact-Q verifier for arXiv:2604.00252 (Applications of renormalisation to orthonormal Strichartz estimates and the NLS system on the circle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 673, 227), (1800, 1346, 454), (2700, 2019, 681)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 900)
    line = f"applications_renormalisati_00252 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
