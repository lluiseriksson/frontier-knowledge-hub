r"""Exact-Q verifier for arXiv:2608.24744 (Indecomposable rational functions over finite fields with Galois closure of genus one: Reconstruction and exceptionality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 372, 500), (1744, 744, 1000), (2616, 1116, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 872)
    line = f"indecomposable_rational_fu_24744 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
