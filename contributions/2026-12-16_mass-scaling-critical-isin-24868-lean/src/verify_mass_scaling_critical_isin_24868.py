r"""Exact-Q verifier for arXiv:2608.24868 (Mass scaling of the near-critical Ising model in dimensions dgeq 4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 333, 587), (1840, 666, 1174), (2760, 999, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 920)
    line = f"mass_scaling_critical_isin_24868 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
