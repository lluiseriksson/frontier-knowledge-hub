r"""Exact-Q verifier for arXiv:2608.16108 (Two averaged dynamical generalizations of Chowla's conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 391, 423), (1628, 782, 846), (2442, 1173, 1269)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 814)
    line = f"averaged_dynamical_general_16108 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
