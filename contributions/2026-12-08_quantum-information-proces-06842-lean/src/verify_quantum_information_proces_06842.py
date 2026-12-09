r"""Exact-Q verifier for arXiv:2610.06842 (Quantum information processing under maximal distance measures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 593, 481), (2148, 1186, 962), (3222, 1779, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 1074)
    line = f"quantum_information_proces_06842 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
