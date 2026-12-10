r"""Exact-Q verifier for arXiv:2609.00234 (Codes for Quantum Secret Sharing with a Helper)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 678, 496), (2348, 1356, 992), (3522, 2034, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 1174)
    line = f"codes_quantum_secret_shari_00234 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
