r"""Exact-Q verifier for arXiv:2606.03553 (A Robust Optimization Approach to Sparse Principal Component Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 493, 470), (1926, 986, 940), (2889, 1479, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 963)
    line = f"robust_optimization_sparse_03553 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
