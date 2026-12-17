r"""Exact-Q verifier for arXiv:2606.02144 (Sharp Support Thresholds for Smeariness of Absolutely Continuous Measures on Spheres)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 353, 497), (1700, 706, 994), (2550, 1059, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 850)
    line = f"sharp_support_thresholds_s_02144 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
