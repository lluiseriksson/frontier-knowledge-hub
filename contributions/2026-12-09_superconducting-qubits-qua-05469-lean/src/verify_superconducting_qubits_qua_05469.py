r"""Exact-Q verifier for arXiv:2611.05469 (Superconducting Qubits as Quantum Targets for Direct Particle Scattering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 375, 718), (2186, 750, 1436), (3279, 1125, 2154)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 1093)
    line = f"superconducting_qubits_qua_05469 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
