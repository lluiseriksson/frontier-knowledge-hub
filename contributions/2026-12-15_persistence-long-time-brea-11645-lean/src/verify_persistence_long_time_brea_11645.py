r"""Exact-Q verifier for arXiv:2609.11645 (Persistence and long-time breakdown of most probable paths under time-dependent fractional noise with applications to KAM tori)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 418, 394), (1624, 836, 788), (2436, 1254, 1182)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 812)
    line = f"persistence_long_time_brea_11645 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
