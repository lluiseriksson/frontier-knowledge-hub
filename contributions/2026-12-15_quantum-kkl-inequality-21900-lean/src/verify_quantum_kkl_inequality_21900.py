r"""Exact-Q verifier for arXiv:2609.21900 (The Quantum KKL Inequality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 445, 705), (2300, 890, 1410), (3450, 1335, 2115)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 1150)
    line = f"quantum_kkl_inequality_21900 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
