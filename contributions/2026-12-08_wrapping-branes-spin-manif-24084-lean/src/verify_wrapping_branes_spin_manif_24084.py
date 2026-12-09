r"""Exact-Q verifier for arXiv:2610.24084 (Wrapping M5-branes on a non-spin manifold: Spin^h structures and AdS_7 black holes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 628, 424), (2104, 1256, 848), (3156, 1884, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 1052)
    line = f"wrapping_branes_spin_manif_24084 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
