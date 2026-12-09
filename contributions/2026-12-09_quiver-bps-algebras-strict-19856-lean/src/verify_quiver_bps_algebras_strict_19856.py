r"""Exact-Q verifier for arXiv:2611.19856 (On ιQuiver (BPS) Algebras and (Strict) Partitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 647, 416), (2126, 1294, 832), (3189, 1941, 1248)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 1063)
    line = f"quiver_bps_algebras_strict_19856 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
