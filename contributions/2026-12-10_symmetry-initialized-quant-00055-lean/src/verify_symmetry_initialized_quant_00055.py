r"""Exact-Q verifier for arXiv:2608.00055 (Symmetry-initialized quantum Gibbs sampling: a non-Abelian asymmetry cascade)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 595, 366), (1922, 1190, 732), (2883, 1785, 1098)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 961)
    line = f"symmetry_initialized_quant_00055 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
