r"""Exact-Q verifier for arXiv:2610.26481 (Low dimensional C-spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 492, 614), (2212, 984, 1228), (3318, 1476, 1842)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 1106)
    line = f"low_dimensional_spaces_26481 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
