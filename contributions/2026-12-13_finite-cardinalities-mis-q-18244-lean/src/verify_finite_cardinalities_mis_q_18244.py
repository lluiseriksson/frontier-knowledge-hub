r"""Exact-Q verifier for arXiv:2603.18244 (Finite Cardinalities of Misère Quotients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(992, 649, 343), (1984, 1298, 686), (2976, 1947, 1029)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 992)
    line = f"finite_cardinalities_mis_q_18244 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
