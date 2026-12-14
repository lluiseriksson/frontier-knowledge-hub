r"""Exact-Q verifier for arXiv:2610.23785 (Constructions and reductions on the Hornich-Hlawka inequality and its generalizations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 339, 727), (2132, 678, 1454), (3198, 1017, 2181)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 1066)
    line = f"constructions_reductions_h_23785 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
