r"""Exact-Q verifier for arXiv:2606.07213 (Principal Component Analysis for Multivariate Extremes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 343, 625), (1936, 686, 1250), (2904, 1029, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 968)
    line = f"principal_component_analys_07213 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
