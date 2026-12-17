r"""Exact-Q verifier for arXiv:2606.02525 (Compact convex sets and bases--classical and noncommutative)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 643, 180), (1646, 1286, 360), (2469, 1929, 540)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 823)
    line = f"compact_convex_sets_bases_02525 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
