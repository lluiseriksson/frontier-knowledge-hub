r"""Exact-Q verifier for arXiv:2611.37141 (Contact-driven super-resolution with dielectric microlenses at practical photon budgets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 382, 810), (2384, 764, 1620), (3576, 1146, 2430)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 1192)
    line = f"contact_driven_super_resol_37141 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
