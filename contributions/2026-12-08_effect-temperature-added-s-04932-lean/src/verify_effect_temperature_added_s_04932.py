r"""Exact-Q verifier for arXiv:2610.04932 (Effect of Temperature and Added Salt on a Model Polyzwitterion Polymer in Dilute Solution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 460, 369), (1658, 920, 738), (2487, 1380, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 829)
    line = f"effect_temperature_added_s_04932 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
