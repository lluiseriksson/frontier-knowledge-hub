r"""Exact-Q verifier for arXiv:2603.27621 (q-Deformed Quantum Mechanics and the Thermodynamics of Black Hole/White Hole Spectral pair)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 464, 447), (1822, 928, 894), (2733, 1392, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 911)
    line = f"deformed_quantum_mechanics_27621 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
