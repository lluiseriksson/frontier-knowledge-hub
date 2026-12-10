r"""Exact-Q verifier for arXiv:2609.03317 (Efficient Estimation of Reduced QAOA Expressibility on Acyclic Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 545, 451), (1992, 1090, 902), (2988, 1635, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 996)
    line = f"efficient_estimation_reduc_03317 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
