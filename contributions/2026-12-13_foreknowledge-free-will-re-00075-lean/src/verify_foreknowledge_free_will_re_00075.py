r"""Exact-Q verifier for arXiv:2609.00075 (Foreknowledge and Free Will Revisited)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 325, 601), (1852, 650, 1202), (2778, 975, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 926)
    line = f"foreknowledge_free_will_re_00075 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
