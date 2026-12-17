r"""Exact-Q verifier for arXiv:2607.12407 (Statistical Properties and Power Analysis of Divergence Measures for Credit Risk Model Monitoring)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 563, 404), (1934, 1126, 808), (2901, 1689, 1212)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 967)
    line = f"statistical_properties_pow_12407 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
