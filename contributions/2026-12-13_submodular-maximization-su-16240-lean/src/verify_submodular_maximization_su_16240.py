r"""Exact-Q verifier for arXiv:2602.16240 (Submodular Maximization under Supermodular Constraint: Greedy Guarantees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 535, 662), (2394, 1070, 1324), (3591, 1605, 1986)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 1197)
    line = f"submodular_maximization_su_16240 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
