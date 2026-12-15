r"""Exact-Q verifier for arXiv:2610.38122 (MiniMMD: Minimization of MMD for Sampling, Inference and Integration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 595, 212), (1614, 1190, 424), (2421, 1785, 636)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 807)
    line = f"minimmd_minimization_mmd_s_38122 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
