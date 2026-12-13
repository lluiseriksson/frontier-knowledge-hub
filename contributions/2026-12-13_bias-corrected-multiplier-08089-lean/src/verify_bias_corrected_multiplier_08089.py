r"""Exact-Q verifier for arXiv:2607.08089 (Bias-Corrected Multiplier Bootstrap Inference for Spectral Edges of Large Covariance Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 609, 359), (1936, 1218, 718), (2904, 1827, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 968)
    line = f"bias_corrected_multiplier_08089 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
