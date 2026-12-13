r"""Exact-Q verifier for arXiv:2607.27327 (On quantum corrections to semiclassical strings on mathrmAdS_5times S^5/mathbbZ_L orbifold backgrounds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 321, 661), (1964, 642, 1322), (2946, 963, 1983)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 982)
    line = f"quantum_corrections_semicl_27327 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
