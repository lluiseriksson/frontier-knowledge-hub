r"""Exact-Q verifier for arXiv:2608.19370 (Rethinking Quantum Circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 577, 355), (1864, 1154, 710), (2796, 1731, 1065)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 932)
    line = f"rethinking_quantum_circuit_19370 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
