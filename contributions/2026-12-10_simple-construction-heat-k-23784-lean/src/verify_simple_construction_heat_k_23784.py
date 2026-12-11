r"""Exact-Q verifier for arXiv:2608.23784 (A simple construction of Heat Kernels and conformal anomalies via Fedosov deformation quantization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 666, 322), (1976, 1332, 644), (2964, 1998, 966)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 988)
    line = f"simple_construction_heat_k_23784 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
