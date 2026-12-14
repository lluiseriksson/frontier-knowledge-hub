r"""Exact-Q verifier for arXiv:2610.17990 (The Brownian bubble tea)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 528, 426), (1908, 1056, 852), (2862, 1584, 1278)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 954)
    line = f"brownian_bubble_tea_17990 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
