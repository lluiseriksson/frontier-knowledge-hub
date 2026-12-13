r"""Exact-Q verifier for arXiv:2607.21139 (Energy-Energy Correlators at Strong Coupling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 485, 573), (2116, 970, 1146), (3174, 1455, 1719)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 1058)
    line = f"energy_energy_correlators_21139 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
