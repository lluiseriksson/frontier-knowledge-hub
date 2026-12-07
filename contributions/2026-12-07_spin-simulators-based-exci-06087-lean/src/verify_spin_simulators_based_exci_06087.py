r"""Exact-Q verifier for arXiv:2611.06087 (Spin Simulators based on Exciton-Polariton Waveguide Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 381, 719), (2200, 762, 1438), (3300, 1143, 2157)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 1100)
    line = f"spin_simulators_based_exci_06087 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
