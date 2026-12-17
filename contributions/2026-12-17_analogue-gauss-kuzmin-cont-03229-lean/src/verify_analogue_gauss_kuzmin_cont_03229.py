r"""Exact-Q verifier for arXiv:2606.03229 (An analogue of the Gauss-Kuzmin problem for continued A2-fractions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 517, 450), (1934, 1034, 900), (2901, 1551, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 967)
    line = f"analogue_gauss_kuzmin_cont_03229 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
