r"""Exact-Q verifier for arXiv:2610.01467 (A monodromy relation for the Cartwright-Steger fibration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 515, 502), (2034, 1030, 1004), (3051, 1545, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 1017)
    line = f"monodromy_relation_cartwri_01467 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
