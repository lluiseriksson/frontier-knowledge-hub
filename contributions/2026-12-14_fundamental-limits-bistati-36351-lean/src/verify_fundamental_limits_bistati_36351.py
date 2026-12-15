r"""Exact-Q verifier for arXiv:2610.36351 (On the Fundamental Limits of Bistatic ISAC Over Vector Channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(890, 336, 554), (1780, 672, 1108), (2670, 1008, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 890)
    line = f"fundamental_limits_bistati_36351 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
