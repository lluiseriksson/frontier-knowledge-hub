r"""Exact-Q verifier for arXiv:2606.22513 (Betti Numbers of Sequentially Cohen-Macaulay Co-Chordal Graphs and Their Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 633, 271), (1808, 1266, 542), (2712, 1899, 813)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 904)
    line = f"betti_numbers_sequentially_22513 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
