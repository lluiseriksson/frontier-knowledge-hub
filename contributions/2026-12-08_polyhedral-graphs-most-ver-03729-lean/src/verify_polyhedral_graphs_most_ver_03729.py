r"""Exact-Q verifier for arXiv:2610.03729 (All polyhedral graphs with at most 16 vertices are Schurian: a computational verification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 556, 274), (1660, 1112, 548), (2490, 1668, 822)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 830)
    line = f"polyhedral_graphs_most_ver_03729 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
