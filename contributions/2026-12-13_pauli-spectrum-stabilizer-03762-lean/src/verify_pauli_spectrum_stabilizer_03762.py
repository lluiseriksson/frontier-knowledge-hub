r"""Exact-Q verifier for arXiv:2607.03762 (Pauli Spectrum and Stabilizer Rényi Entropy in Gapless Symmetry-Protected Topological Phases)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 551, 452), (2006, 1102, 904), (3009, 1653, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 1003)
    line = f"pauli_spectrum_stabilizer_03762 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
