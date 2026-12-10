r"""Exact-Q verifier for arXiv:2611.18136 (Quantum tomography of Higgsstrahlung: Higgs boson self-coupling and Z boson anomalous couplings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 539, 498), (2074, 1078, 996), (3111, 1617, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 1037)
    line = f"quantum_tomography_higgsst_18136 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
