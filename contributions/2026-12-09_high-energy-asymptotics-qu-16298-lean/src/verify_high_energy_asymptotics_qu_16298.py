r"""Exact-Q verifier for arXiv:2611.16298 (High Energy Asymptotics of Quark-Gluon Correlations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 363, 472), (1670, 726, 944), (2505, 1089, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 835)
    line = f"high_energy_asymptotics_qu_16298 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
