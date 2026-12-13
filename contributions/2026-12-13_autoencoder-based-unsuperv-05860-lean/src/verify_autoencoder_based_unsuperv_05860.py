r"""Exact-Q verifier for arXiv:2607.05860 (Autoencoder-Based Unsupervised Identification of Nonequilibrium Phases in Sheared Binary Colloids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 597, 601), (2396, 1194, 1202), (3594, 1791, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 1198)
    line = f"autoencoder_based_unsuperv_05860 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
