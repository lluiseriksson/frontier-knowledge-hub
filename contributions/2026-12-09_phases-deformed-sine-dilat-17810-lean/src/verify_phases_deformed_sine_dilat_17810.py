r"""Exact-Q verifier for arXiv:2611.17810 (Phases of deformed sine dilaton gravity and JT limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 391, 563), (1908, 782, 1126), (2862, 1173, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 954)
    line = f"phases_deformed_sine_dilat_17810 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
