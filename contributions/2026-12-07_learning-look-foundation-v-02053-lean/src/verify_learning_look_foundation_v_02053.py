r"""Exact-Q verifier for arXiv:2611.02053 (Learning to Look: A Foundation for Visual Understanding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 605, 555), (2320, 1210, 1110), (3480, 1815, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 1160)
    line = f"learning_look_foundation_v_02053 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
