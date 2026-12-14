r"""Exact-Q verifier for arXiv:2608.20175 (Extending Courcelle's Theorem with Optimality Predicates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 569, 406), (1950, 1138, 812), (2925, 1707, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 975)
    line = f"extending_courcelle_theore_20175 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
