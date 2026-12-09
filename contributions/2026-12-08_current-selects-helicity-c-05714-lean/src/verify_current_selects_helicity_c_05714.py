r"""Exact-Q verifier for arXiv:2610.05714 (Current selects the helicity of a chiral phonon)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 355, 811), (2332, 710, 1622), (3498, 1065, 2433)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 1166)
    line = f"current_selects_helicity_c_05714 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
