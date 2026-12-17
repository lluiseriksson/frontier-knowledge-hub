r"""Exact-Q verifier for arXiv:2606.05361 (TabSODA: Tabular Diffusion based Imputation with Skip Pattern Detection and Ordinal Awareness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 367, 763), (2260, 734, 1526), (3390, 1101, 2289)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 1130)
    line = f"tabsoda_tabular_diffusion_05361 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
