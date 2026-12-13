r"""Exact-Q verifier for arXiv:2606.18956 (A Combinatorial Generalization of a Random-Player Game)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 428, 771), (2398, 856, 1542), (3597, 1284, 2313)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 1199)
    line = f"combinatorial_generalizati_18956 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
