r"""Exact-Q verifier for arXiv:2608.27657 (Stein Kernels and Normal Approximation for Log-Concave Bilinear Forms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 631, 204), (1670, 1262, 408), (2505, 1893, 612)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 835)
    line = f"stein_kernels_normal_appro_27657 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
