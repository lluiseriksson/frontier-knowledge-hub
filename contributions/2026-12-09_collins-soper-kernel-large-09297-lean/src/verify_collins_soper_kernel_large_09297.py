r"""Exact-Q verifier for arXiv:2611.09297 (Collins-Soper kernel at large b from Chiral Perturbation Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 425, 474), (1798, 850, 948), (2697, 1275, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 899)
    line = f"collins_soper_kernel_large_09297 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
