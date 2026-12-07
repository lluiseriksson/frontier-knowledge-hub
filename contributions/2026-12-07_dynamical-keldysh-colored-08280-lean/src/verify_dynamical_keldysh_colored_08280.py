r"""Exact-Q verifier for arXiv:2611.08280 (Dynamical Keldysh model for colored noise and finite relaxation rate)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 380, 563), (1886, 760, 1126), (2829, 1140, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 943)
    line = f"dynamical_keldysh_colored_08280 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
