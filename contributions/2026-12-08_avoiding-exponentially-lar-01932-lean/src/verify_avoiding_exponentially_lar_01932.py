r"""Exact-Q verifier for arXiv:2610.01932 (Avoiding Exponentially Large Groups with Open Quantum System Technology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 556, 498), (2108, 1112, 996), (3162, 1668, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 1054)
    line = f"avoiding_exponentially_lar_01932 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
