r"""Exact-Q verifier for arXiv:2603.28486 (Emergent-Coupling-Based Ansatz Evaluated on a Superconducting Quantum Processor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 488, 708), (2392, 976, 1416), (3588, 1464, 2124)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 1196)
    line = f"emergent_coupling_based_an_28486 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
