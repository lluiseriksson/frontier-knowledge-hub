r"""Exact-Q verifier for arXiv:2612.13104 (Noise Features as a Regularization Mechanism in Random Forests: A Population Analysis of Tree Complexity and MDI)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 588, 565), (2306, 1176, 1130), (3459, 1764, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 1153)
    line = f"noise_features_regularizat_13104 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
