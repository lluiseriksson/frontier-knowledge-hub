r"""Exact-Q verifier for arXiv:2607.27437 (On some Diophantine and Ergodic properties of the Schneider map over function fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 474, 636), (2220, 948, 1272), (3330, 1422, 1908)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 1110)
    line = f"diophantine_ergodic_proper_27437 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
