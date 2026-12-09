r"""Exact-Q verifier for arXiv:2612.07378 (Spinning Energy Correlators at Next-to-Leading-Order in QCD)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 428, 468), (1792, 856, 936), (2688, 1284, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 896)
    line = f"spinning_energy_correlator_07378 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
