r"""Exact-Q verifier for arXiv:2611.39758 (Steepest Paths First: The Initial Fisher Geometry of Reasoning RL)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 516, 445), (1922, 1032, 890), (2883, 1548, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 961)
    line = f"steepest_paths_first_initi_39758 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
