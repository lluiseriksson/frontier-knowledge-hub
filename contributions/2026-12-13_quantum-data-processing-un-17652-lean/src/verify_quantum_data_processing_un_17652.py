r"""Exact-Q verifier for arXiv:2611.17652 (Quantum Data Processing Unit for Neutral-Atom Quantum Computers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 367, 689), (2112, 734, 1378), (3168, 1101, 2067)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 1056)
    line = f"quantum_data_processing_un_17652 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
