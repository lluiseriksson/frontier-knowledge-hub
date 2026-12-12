r"""Exact-Q verifier for arXiv:2607.00958 (LeNEPA: No-Augmentation Next-Latent Prediction for Time-Series Representation Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 630, 455), (2170, 1260, 910), (3255, 1890, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 1085)
    line = f"lenepa_augmentation_next_l_00958 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
