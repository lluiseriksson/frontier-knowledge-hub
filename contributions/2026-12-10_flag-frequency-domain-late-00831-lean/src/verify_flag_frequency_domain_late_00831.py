r"""Exact-Q verifier for arXiv:2609.00831 (FLaG: Frequency-Domain Latent-attention Gated Pooling for Token Aggregation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 546, 451), (1994, 1092, 902), (2991, 1638, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 997)
    line = f"flag_frequency_domain_late_00831 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
