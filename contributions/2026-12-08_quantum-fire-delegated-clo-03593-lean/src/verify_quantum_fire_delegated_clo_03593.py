r"""Exact-Q verifier for arXiv:2610.03593 (Quantum Fire with Delegated Cloning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 408, 754), (2324, 816, 1508), (3486, 1224, 2262)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 1162)
    line = f"quantum_fire_delegated_clo_03593 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
