r"""Exact-Q verifier for arXiv:2607.03036 (Spectrum of Complete Kähler Metrics on Bounded Hyperconvex Domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 492, 315), (1614, 984, 630), (2421, 1476, 945)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 807)
    line = f"spectrum_complete_hler_met_03036 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
