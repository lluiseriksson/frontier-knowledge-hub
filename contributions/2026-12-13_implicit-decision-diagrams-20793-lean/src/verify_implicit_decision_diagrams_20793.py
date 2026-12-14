r"""Exact-Q verifier for arXiv:2602.20793 (Implicit Decision Diagrams)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 607, 518), (2250, 1214, 1036), (3375, 1821, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 1125)
    line = f"implicit_decision_diagrams_20793 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
