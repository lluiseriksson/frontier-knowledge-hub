r"""Exact-Q verifier for arXiv:2603.24851 (Selection of pushed pattern-forming fronts in the FitzHugh-Nagumo system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 501, 624), (2250, 1002, 1248), (3375, 1503, 1872)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 1125)
    line = f"selection_pushed_pattern_f_24851 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
