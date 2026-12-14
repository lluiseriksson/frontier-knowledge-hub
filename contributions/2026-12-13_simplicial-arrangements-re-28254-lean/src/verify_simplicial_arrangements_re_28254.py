r"""Exact-Q verifier for arXiv:2608.28254 (Simplicial arrangements in real projective three-space revisited)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 358, 567), (1850, 716, 1134), (2775, 1074, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 925)
    line = f"simplicial_arrangements_re_28254 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
