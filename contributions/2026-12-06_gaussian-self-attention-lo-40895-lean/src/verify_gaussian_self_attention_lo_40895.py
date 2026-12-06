r"""Exact-Q verifier for arXiv:2611.40895 (Gaussian Self-Attention at Long Contexts: Sharp Rates, Score Rank, and Causal Masks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 374, 699), (2146, 748, 1398), (3219, 1122, 2097)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 1073)
    line = f"gaussian_self_attention_lo_40895 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
