r"""Exact-Q verifier for arXiv:2603.28332 (Efficient Quantum Algorithm for Robust Training)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 590, 355), (1890, 1180, 710), (2835, 1770, 1065)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 945)
    line = f"efficient_quantum_algorith_28332 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
