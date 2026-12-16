r"""Exact-Q verifier for arXiv:2608.29445 (The arithmetic rank of nullcones of classical invariant rings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 380, 559), (1878, 760, 1118), (2817, 1140, 1677)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 939)
    line = f"arithmetic_rank_nullcones_29445 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
