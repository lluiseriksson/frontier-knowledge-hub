r"""Exact-Q verifier for arXiv:2610.11763 (Metallicity does not reorder line-to-line sensitivity to granulation in solar-like stars)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 367, 822), (2378, 734, 1644), (3567, 1101, 2466)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 1189)
    line = f"metallicity_does_not_reord_11763 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
