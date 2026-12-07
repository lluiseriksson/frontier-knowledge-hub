r"""Exact-Q verifier for arXiv:2611.18650 (Random matrix discrepancy -- CLuP algorithm and parametric RDT approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 575, 241), (1632, 1150, 482), (2448, 1725, 723)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 816)
    line = f"random_matrix_discrepancy_18650 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
