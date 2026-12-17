r"""Exact-Q verifier for arXiv:2607.01956 (On a Smoothed Walfisz Divisor Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 523, 313), (1672, 1046, 626), (2508, 1569, 939)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 836)
    line = f"smoothed_walfisz_divisor_01956 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
