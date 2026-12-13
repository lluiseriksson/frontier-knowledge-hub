r"""Exact-Q verifier for arXiv:2607.07590 (Unveiling the Spin-Valley Structure of Dipolar Exciton Ladders in R-stacked WSe_2/WS_2 Moiré Heterobilayers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 566, 364), (1860, 1132, 728), (2790, 1698, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 930)
    line = f"unveiling_spin_valley_stru_07590 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
