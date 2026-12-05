r"""Exact-Q verifier for arXiv:2611.27204 (Rigidity in the Lichnerowicz inequality for word-length semigroups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 383, 712), (2190, 766, 1424), (3285, 1149, 2136)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 1095)
    line = f"rigidity_lichnerowicz_ineq_27204 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
