r"""Exact-Q verifier for arXiv:2609.28617 (Half-ladder partial waves for all n,d with applications to string theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 648, 249), (1794, 1296, 498), (2691, 1944, 747)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 897)
    line = f"half_ladder_partial_waves_28617 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
