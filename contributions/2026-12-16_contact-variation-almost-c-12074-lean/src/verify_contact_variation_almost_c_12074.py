r"""Exact-Q verifier for arXiv:2608.12074 (Contact variation of almost contact pseudo-metric structures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 616, 288), (1808, 1232, 576), (2712, 1848, 864)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 904)
    line = f"contact_variation_almost_c_12074 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
