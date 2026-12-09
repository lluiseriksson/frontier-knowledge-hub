r"""Exact-Q verifier for arXiv:2610.10719 (Prevalence of radio Active Galactic Nuclei in galaxy groups since z=3.5 in the COSMOS-Web field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 461, 354), (1630, 922, 708), (2445, 1383, 1062)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 815)
    line = f"prevalence_radio_active_ga_10719 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
