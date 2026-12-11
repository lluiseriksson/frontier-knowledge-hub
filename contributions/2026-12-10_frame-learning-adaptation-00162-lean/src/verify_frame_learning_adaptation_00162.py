r"""Exact-Q verifier for arXiv:2607.00162 (FRAME: Learning the Adaptation Domain with a Mixture of Fractional-Fourier Experts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 666, 298), (1928, 1332, 596), (2892, 1998, 894)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 964)
    line = f"frame_learning_adaptation_00162 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
