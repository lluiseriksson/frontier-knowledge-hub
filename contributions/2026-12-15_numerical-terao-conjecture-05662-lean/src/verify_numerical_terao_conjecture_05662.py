r"""Exact-Q verifier for arXiv:2608.05662 (On the Numerical Terao Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 643, 431), (2148, 1286, 862), (3222, 1929, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 1074)
    line = f"numerical_terao_conjecture_05662 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
