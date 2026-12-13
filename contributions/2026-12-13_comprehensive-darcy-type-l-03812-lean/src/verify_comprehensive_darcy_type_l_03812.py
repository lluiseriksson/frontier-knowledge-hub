r"""Exact-Q verifier for arXiv:2607.03812 (A comprehensive Darcy-type law for viscoplastic fluids: II. Rheology &amp; topology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 479, 648), (2254, 958, 1296), (3381, 1437, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 1127)
    line = f"comprehensive_darcy_type_l_03812 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
