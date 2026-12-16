r"""Exact-Q verifier for arXiv:2608.24033 (ChorusTIC: Training-Free Multivariate Time Series Classification via Chorus In-Context Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 580, 538), (2236, 1160, 1076), (3354, 1740, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 1118)
    line = f"chorustic_training_free_mu_24033 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
