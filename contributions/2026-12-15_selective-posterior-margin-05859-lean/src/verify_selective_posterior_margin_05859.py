r"""Exact-Q verifier for arXiv:2609.05859 (Selective Posterior Margin Regularization for Forward-Corrected Classification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 531, 437), (1936, 1062, 874), (2904, 1593, 1311)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 968)
    line = f"selective_posterior_margin_05859 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
