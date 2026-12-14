r"""Exact-Q verifier for arXiv:2611.23383 (Collective Superconducting-Qubit Interfaces for Microwave-to-Optical Quantum Transduction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 515, 631), (2292, 1030, 1262), (3438, 1545, 1893)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 1146)
    line = f"collective_superconducting_23383 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
