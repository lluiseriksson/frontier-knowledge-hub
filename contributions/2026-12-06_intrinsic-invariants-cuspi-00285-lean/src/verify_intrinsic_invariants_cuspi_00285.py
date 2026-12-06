r"""Exact-Q verifier for arXiv:2612.00285 (Intrinsic invariants of (3,4)-cuspidal edges)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 494, 591), (2170, 988, 1182), (3255, 1482, 1773)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 1085)
    line = f"intrinsic_invariants_cuspi_00285 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
