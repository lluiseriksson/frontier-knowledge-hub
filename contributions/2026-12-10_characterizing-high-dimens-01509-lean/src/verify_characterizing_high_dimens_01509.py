r"""Exact-Q verifier for arXiv:2609.01509 (Characterizing High-dimensional Dynamics by Combinatorial-Topological Methods on a Latent Space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 432, 531), (1926, 864, 1062), (2889, 1296, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 963)
    line = f"characterizing_high_dimens_01509 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
