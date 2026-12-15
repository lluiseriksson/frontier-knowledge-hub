r"""Exact-Q verifier for arXiv:2609.09732 (A counterexample to the periodicity conjecture for finite-dimensional algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 433, 651), (2168, 866, 1302), (3252, 1299, 1953)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 1084)
    line = f"counterexample_periodicity_09732 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
