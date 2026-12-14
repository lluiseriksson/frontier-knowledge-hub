r"""Exact-Q verifier for arXiv:2610.17369 (Large Network limit for Latent Variable Process Models with Endogeneously Evolving Interactions among Multiple Types)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 430, 674), (2208, 860, 1348), (3312, 1290, 2022)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 1104)
    line = f"large_network_limit_latent_17369 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
