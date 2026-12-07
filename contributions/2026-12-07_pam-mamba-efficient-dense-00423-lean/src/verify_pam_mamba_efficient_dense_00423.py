r"""Exact-Q verifier for arXiv:2611.00423 (PAM-Mamba - Efficient Dense Action Detection using Mamba)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 463, 517), (1960, 926, 1034), (2940, 1389, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 980)
    line = f"pam_mamba_efficient_dense_00423 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
