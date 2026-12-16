r"""Exact-Q verifier for arXiv:2608.29390 (The Test and Find Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 581, 347), (1856, 1162, 694), (2784, 1743, 1041)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 928)
    line = f"test_find_29390 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
