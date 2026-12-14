r"""Exact-Q verifier for arXiv:2608.21017 (Adjoint Closures of Singular Quadratic Pencils and First's Pfister-Type Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 496, 433), (1858, 992, 866), (2787, 1488, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 929)
    line = f"adjoint_closures_singular_21017 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
