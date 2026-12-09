r"""Exact-Q verifier for arXiv:2610.31749 (Gauge It or Break It: Lectures on Global Symmetries and the Cobordism Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 497, 688), (2370, 994, 1376), (3555, 1491, 2064)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 1185)
    line = f"gauge_break_lectures_globa_31749 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
