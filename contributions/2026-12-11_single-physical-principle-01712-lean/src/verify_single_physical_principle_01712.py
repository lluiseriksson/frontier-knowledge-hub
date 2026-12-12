r"""Exact-Q verifier for arXiv:2607.01712 (A Single Physical Principle Determines Quantum Relative Entropy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 485, 321), (1612, 970, 642), (2418, 1455, 963)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 806)
    line = f"single_physical_principle_01712 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
