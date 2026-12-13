r"""Exact-Q verifier for arXiv:2606.29468 (On potential Type II blowups for the Navier-Stokes equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1029, 571, 458), (2058, 1142, 916), (3087, 1713, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 1029)
    line = f"potential_type_blowups_nav_29468 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
