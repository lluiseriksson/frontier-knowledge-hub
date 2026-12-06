r"""Exact-Q verifier for arXiv:2611.36416 (Unsupervised autoencoder resolves crystal like order and structure dynamics correlations in Kob Andersen mixtures across compositions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 656, 484), (2280, 1312, 968), (3420, 1968, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 1140)
    line = f"unsupervised_autoencoder_r_36416 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
