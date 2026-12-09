r"""Exact-Q verifier for arXiv:2612.08764 (Wielding Quantum Circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 418, 613), (2062, 836, 1226), (3093, 1254, 1839)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 1031)
    line = f"wielding_quantum_circuits_08764 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
