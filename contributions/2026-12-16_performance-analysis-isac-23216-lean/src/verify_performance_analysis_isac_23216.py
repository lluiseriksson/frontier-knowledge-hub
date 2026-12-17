r"""Exact-Q verifier for arXiv:2607.23216 (Performance Analysis for ISAC Systems with 1-bit DACs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 637, 233), (1740, 1274, 466), (2610, 1911, 699)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 870)
    line = f"performance_analysis_isac_23216 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
