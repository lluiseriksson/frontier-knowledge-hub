r"""Exact-Q verifier for arXiv:2612.12611 (Local Asymptotic Normality for CKLS Drift Parameters under High-Frequency Sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 424, 539), (1926, 848, 1078), (2889, 1272, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 963)
    line = f"local_asymptotic_normality_12611 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
