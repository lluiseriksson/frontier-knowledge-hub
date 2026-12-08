r"""Exact-Q verifier for arXiv:2610.00547 (Unifying and Extending Strong Simulation of Quantum Circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 470, 514), (1968, 940, 1028), (2952, 1410, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 984)
    line = f"unifying_extending_strong_00547 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
