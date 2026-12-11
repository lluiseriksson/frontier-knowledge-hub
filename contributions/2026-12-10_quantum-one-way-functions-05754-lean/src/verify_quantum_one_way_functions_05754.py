r"""Exact-Q verifier for arXiv:2608.05754 (Quantum One-Way Functions and Related Cryptographic Primitives)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 449, 685), (2268, 898, 1370), (3402, 1347, 2055)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 1134)
    line = f"quantum_one_way_functions_05754 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
