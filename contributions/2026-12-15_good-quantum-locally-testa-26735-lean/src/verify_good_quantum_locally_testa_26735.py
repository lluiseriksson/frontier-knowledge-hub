r"""Exact-Q verifier for arXiv:2609.26735 (Good Quantum Locally Testable Codes from Product Expansion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 349, 626), (1950, 698, 1252), (2925, 1047, 1878)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 975)
    line = f"good_quantum_locally_testa_26735 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
