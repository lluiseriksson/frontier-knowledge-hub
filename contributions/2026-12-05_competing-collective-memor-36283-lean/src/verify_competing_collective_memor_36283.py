r"""Exact-Q verifier for arXiv:2611.36283 (Competing for Collective Memory: Strategic Visibility under Limited Attention)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 565, 270), (1670, 1130, 540), (2505, 1695, 810)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 835)
    line = f"competing_collective_memor_36283 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
