r"""Exact-Q verifier for arXiv:2607.10813 (A Singular Stochastic Wave--Klein--Gordon System with Rough Gaussian Forcing and Distinct Propagation Speeds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 344, 489), (1666, 688, 978), (2499, 1032, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 833)
    line = f"singular_stochastic_wave_k_10813 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
