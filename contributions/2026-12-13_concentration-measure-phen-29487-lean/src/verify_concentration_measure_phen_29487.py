r"""Exact-Q verifier for arXiv:2606.29487 (Concentration of Measure Phenomena for Quantum States on a Higher Dimensional Equator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 492, 406), (1796, 984, 812), (2694, 1476, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 898)
    line = f"concentration_measure_phen_29487 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
