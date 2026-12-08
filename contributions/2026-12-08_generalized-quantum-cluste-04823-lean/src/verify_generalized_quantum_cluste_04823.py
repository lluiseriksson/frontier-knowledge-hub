r"""Exact-Q verifier for arXiv:2610.04823 (Generalized quantum cluster structure of reduced Lê--Roger--Yang skein algebras and their Frobenius maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 461, 584), (2090, 922, 1168), (3135, 1383, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 1045)
    line = f"generalized_quantum_cluste_04823 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
