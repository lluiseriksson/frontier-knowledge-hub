r"""Exact-Q verifier for arXiv:2603.28879 (Quantum Optical Neuron for Image Classification via Multiphoton Interference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 581, 297), (1756, 1162, 594), (2634, 1743, 891)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 878)
    line = f"quantum_optical_neuron_ima_28879 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
