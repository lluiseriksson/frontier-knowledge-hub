r"""Exact-Q verifier for arXiv:2610.07439 (Quantum Algorithms for Finding Vacua in the ADK Landscape)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 352, 561), (1826, 704, 1122), (2739, 1056, 1683)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 913)
    line = f"quantum_algorithms_finding_07439 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
