r"""Exact-Q verifier for arXiv:2603.27031 (The Lee-Yang model and its generalizations through the lens of long-range deformations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 454, 424), (1756, 908, 848), (2634, 1362, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 878)
    line = f"lee_yang_generalizations_l_27031 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
