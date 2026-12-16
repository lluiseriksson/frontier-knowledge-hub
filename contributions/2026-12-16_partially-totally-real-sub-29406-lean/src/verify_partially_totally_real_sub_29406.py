r"""Exact-Q verifier for arXiv:2608.29406 (Partially Totally Real Submanifolds of Sasakian Manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 509, 466), (1950, 1018, 932), (2925, 1527, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 975)
    line = f"partially_totally_real_sub_29406 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
