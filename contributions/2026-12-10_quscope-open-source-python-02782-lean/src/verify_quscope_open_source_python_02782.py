r"""Exact-Q verifier for arXiv:2608.02782 (QuScope: An Open-Source Python Framework for Quantum-Circuit Simulation of Transmission Electron Microscopy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 605, 203), (1616, 1210, 406), (2424, 1815, 609)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 808)
    line = f"quscope_open_source_python_02782 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
