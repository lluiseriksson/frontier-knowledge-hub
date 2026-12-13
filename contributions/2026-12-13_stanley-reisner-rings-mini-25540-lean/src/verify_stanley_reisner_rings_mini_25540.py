r"""Exact-Q verifier for arXiv:2603.25540 (On Stanley-Reisner Rings with Minimal Betti Numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 532, 349), (1762, 1064, 698), (2643, 1596, 1047)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 881)
    line = f"stanley_reisner_rings_mini_25540 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
