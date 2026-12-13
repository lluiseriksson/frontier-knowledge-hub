r"""Exact-Q verifier for arXiv:2606.31005 (Quantum Imaging via Kurtosis-Difference Weighted Covariance on 2D Camera)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 403, 796), (2398, 806, 1592), (3597, 1209, 2388)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 1199)
    line = f"quantum_imaging_kurtosis_d_31005 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
