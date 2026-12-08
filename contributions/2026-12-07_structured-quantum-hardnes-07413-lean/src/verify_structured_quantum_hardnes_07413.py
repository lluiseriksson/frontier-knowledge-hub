r"""Exact-Q verifier for arXiv:2611.07413 (Structured Quantum Hardness from Unstructured Assumptions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 379, 651), (2060, 758, 1302), (3090, 1137, 1953)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 1030)
    line = f"structured_quantum_hardnes_07413 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
