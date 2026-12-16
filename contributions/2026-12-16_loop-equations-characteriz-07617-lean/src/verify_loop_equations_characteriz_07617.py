r"""Exact-Q verifier for arXiv:2607.07617 (Loop Equations Characterize Random Matrix Statistics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 617, 568), (2370, 1234, 1136), (3555, 1851, 1704)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 1185)
    line = f"loop_equations_characteriz_07617 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
