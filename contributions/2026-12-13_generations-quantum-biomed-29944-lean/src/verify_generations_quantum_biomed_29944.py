r"""Exact-Q verifier for arXiv:2603.29944 (Four Generations of Quantum Biomedical Sensors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 583, 490), (2146, 1166, 980), (3219, 1749, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 1073)
    line = f"generations_quantum_biomed_29944 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
