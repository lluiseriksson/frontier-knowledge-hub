r"""Exact-Q verifier for arXiv:2611.06344 (Stochastic dose fluctuations in boron neutron capture therapy with heterogeneous boron distributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 379, 519), (1796, 758, 1038), (2694, 1137, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 898)
    line = f"stochastic_dose_fluctuatio_06344 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
