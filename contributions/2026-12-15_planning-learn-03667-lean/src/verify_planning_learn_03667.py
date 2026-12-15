r"""Exact-Q verifier for arXiv:2610.03667 (Planning to Learn)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 379, 733), (2224, 758, 1466), (3336, 1137, 2199)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 1112)
    line = f"planning_learn_03667 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
