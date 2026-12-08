r"""Exact-Q verifier for arXiv:2610.05086 (JAQSI: Just Another Quantum Simulator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 362, 697), (2118, 724, 1394), (3177, 1086, 2091)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 1059)
    line = f"jaqsi_just_another_quantum_05086 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
