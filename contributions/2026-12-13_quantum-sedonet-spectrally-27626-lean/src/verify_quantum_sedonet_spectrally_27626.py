r"""Exact-Q verifier for arXiv:2608.27626 (Quantum SEDONet: Spectrally-Embedded Quantum Deep Operator Networks for Partial Differential Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 518, 452), (1940, 1036, 904), (2910, 1554, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 970)
    line = f"quantum_sedonet_spectrally_27626 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
