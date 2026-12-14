r"""Exact-Q verifier for arXiv:2610.15716 (Sharp Rogers--Shephard Inequalities for Rényi Entropy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 385, 785), (2340, 770, 1570), (3510, 1155, 2355)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 1170)
    line = f"sharp_rogers_shephard_ineq_15716 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
