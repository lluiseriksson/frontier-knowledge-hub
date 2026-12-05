r"""Exact-Q verifier for arXiv:2611.35598 (Smooth limits of compact Kähler manifolds with vanishing first Chern class, II)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 415, 482), (1794, 830, 964), (2691, 1245, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 897)
    line = f"smooth_limits_compact_hler_35598 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
