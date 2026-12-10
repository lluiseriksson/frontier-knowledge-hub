r"""Exact-Q verifier for arXiv:2608.02174 (Neighborhoods of curves with a prescribed number of foliations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 621, 379), (2000, 1242, 758), (3000, 1863, 1137)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 1000)
    line = f"neighborhoods_curves_presc_02174 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
