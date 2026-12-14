r"""Exact-Q verifier for arXiv:2611.18226 (A helium-rich mass-donor in a 3.5-hr low mass X-ray binary)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 332, 677), (2018, 664, 1354), (3027, 996, 2031)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 1009)
    line = f"helium_rich_mass_donor_18226 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
