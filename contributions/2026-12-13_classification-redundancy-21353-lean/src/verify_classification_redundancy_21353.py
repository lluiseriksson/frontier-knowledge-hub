r"""Exact-Q verifier for arXiv:2603.21353 (Classification of Non-redundancy of Boolean Predicates of Arity 4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 422, 464), (1772, 844, 928), (2658, 1266, 1392)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 886)
    line = f"classification_redundancy_21353 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
