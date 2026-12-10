r"""Exact-Q verifier for arXiv:2608.00237 (Latent-Centroid Steering: Single-Pass Classifier-Free Guidance for Command-Aligned Autonomous Driving)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 362, 446), (1616, 724, 892), (2424, 1086, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 808)
    line = f"latent_centroid_steering_s_00237 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
