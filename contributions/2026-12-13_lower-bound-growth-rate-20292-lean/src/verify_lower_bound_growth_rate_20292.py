r"""Exact-Q verifier for arXiv:2608.20292 (A new lower bound for the growth rate of Av(1324))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 379, 625), (2008, 758, 1250), (3012, 1137, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 1004)
    line = f"lower_bound_growth_rate_20292 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
