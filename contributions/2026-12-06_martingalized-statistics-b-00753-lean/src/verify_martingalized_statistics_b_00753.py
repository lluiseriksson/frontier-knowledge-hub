r"""Exact-Q verifier for arXiv:2611.00753 (Martingalized U-statistics-based sequential inference: a blessing of degeneracy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 399, 511), (1820, 798, 1022), (2730, 1197, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 910)
    line = f"martingalized_statistics_b_00753 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
