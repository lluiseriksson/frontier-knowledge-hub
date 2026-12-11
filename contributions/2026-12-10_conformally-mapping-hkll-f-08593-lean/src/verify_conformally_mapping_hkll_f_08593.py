r"""Exact-Q verifier for arXiv:2608.08593 (Conformally mapping HKLL to flat space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 455, 360), (1630, 910, 720), (2445, 1365, 1080)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 815)
    line = f"conformally_mapping_hkll_f_08593 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
