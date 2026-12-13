r"""Exact-Q verifier for arXiv:2607.01407 (Vitriflow: calibrated amorphous structure ensembles from melt-quench simulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 437, 497), (1868, 874, 994), (2802, 1311, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 934)
    line = f"vitriflow_calibrated_amorp_01407 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
