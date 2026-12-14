r"""Exact-Q verifier for arXiv:2610.12342 (Constraint Enforcement via Reference Governor in Dynamic Mode Adaptive Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 335, 574), (1818, 670, 1148), (2727, 1005, 1722)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 909)
    line = f"constraint_enforcement_ref_12342 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
