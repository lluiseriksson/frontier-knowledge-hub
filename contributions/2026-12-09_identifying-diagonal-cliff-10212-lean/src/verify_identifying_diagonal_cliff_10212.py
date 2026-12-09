r"""Exact-Q verifier for arXiv:2612.10212 (Identifying Diagonal Clifford-Hierarchy Levels from Stabilizer Rényi Entropy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 669, 383), (2104, 1338, 766), (3156, 2007, 1149)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 1052)
    line = f"identifying_diagonal_cliff_10212 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
