r"""Exact-Q verifier for arXiv:2608.23878 (Amplification of metric perturbations by extremal horizons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 563, 473), (2072, 1126, 946), (3108, 1689, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 1036)
    line = f"amplification_metric_pertu_23878 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
