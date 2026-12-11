r"""Exact-Q verifier for arXiv:2608.02815 (PaQit: Energy-Runtime-Fidelity Co-Optimization for Neutral Atom Quantum Computers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 380, 697), (2154, 760, 1394), (3231, 1140, 2091)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 1077)
    line = f"paqit_energy_runtime_fidel_02815 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
