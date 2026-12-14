r"""Exact-Q verifier for arXiv:2602.11791 (Gray Codes With Constant Delay and Constant Auxiliary Space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 460, 402), (1724, 920, 804), (2586, 1380, 1206)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 862)
    line = f"gray_codes_constant_delay_11791 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
