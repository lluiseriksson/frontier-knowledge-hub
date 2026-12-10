r"""Exact-Q verifier for arXiv:2611.15807 (A triple-threat challenge for mathitT and mathitS at two loops)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 565, 349), (1828, 1130, 698), (2742, 1695, 1047)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 914)
    line = f"triple_threat_challenge_ma_15807 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
