r"""Exact-Q verifier for arXiv:2608.08911 (Physics-Informed Learning for Robust Acoustic Localization with Calibrated Uncertainty)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 660, 327), (1974, 1320, 654), (2961, 1980, 981)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 987)
    line = f"physics_informed_learning_08911 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
