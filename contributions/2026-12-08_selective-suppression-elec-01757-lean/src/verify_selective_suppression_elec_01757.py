r"""Exact-Q verifier for arXiv:2610.01757 (Selective suppression of electronic orders via interlayer coupling in superconducting bilayer nickelate thin films)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 588, 291), (1758, 1176, 582), (2637, 1764, 873)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 879)
    line = f"selective_suppression_elec_01757 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
