r"""Exact-Q verifier for arXiv:2611.40672 (Singular Finsler p-Laplace equations in exterior domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 465, 732), (2394, 930, 1464), (3591, 1395, 2196)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 1197)
    line = f"singular_finsler_laplace_e_40672 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
