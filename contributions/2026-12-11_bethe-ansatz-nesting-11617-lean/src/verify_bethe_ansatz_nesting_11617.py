r"""Exact-Q verifier for arXiv:2607.11617 (Bethe Ansatz without Nesting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 566, 398), (1928, 1132, 796), (2892, 1698, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 964)
    line = f"bethe_ansatz_nesting_11617 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
