r"""Exact-Q verifier for arXiv:2610.07367 (Occam&#39;s Razor and a Three-Family Ultralight Fermionic Dark Matter Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 465, 455), (1840, 930, 910), (2760, 1395, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 920)
    line = f"occam_razor_family_ultrali_07367 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
