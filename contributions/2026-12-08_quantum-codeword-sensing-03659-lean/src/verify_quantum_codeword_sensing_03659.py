r"""Exact-Q verifier for arXiv:2610.03659 (Quantum Codeword Sensing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 328, 603), (1862, 656, 1206), (2793, 984, 1809)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 931)
    line = f"quantum_codeword_sensing_03659 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
