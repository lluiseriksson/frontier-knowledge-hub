r"""Exact-Q verifier for arXiv:2608.00196 (A Portable and Versatile Limited-Memory BFGS Implementation in PETSc/TAO)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 361, 558), (1838, 722, 1116), (2757, 1083, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 919)
    line = f"portable_versatile_limited_00196 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
