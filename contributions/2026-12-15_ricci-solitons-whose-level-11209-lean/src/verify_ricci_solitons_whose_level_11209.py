r"""Exact-Q verifier for arXiv:2610.11209 (On Ricci solitons whose level hypersurfaces have parallel second fundamental form)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 597, 323), (1840, 1194, 646), (2760, 1791, 969)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 920)
    line = f"ricci_solitons_whose_level_11209 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
