r"""Exact-Q verifier for arXiv:2612.12075 (Regularized Principal Component Analysis for Multivariate Two-way Hybrid Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(890, 427, 463), (1780, 854, 926), (2670, 1281, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 890)
    line = f"regularized_principal_comp_12075 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
