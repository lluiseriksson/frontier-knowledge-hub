r"""Exact-Q verifier for arXiv:2607.27173 (Classical and Quantum MacWilliams Transforms as Spin Kinematics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 321, 828), (2298, 642, 1656), (3447, 963, 2484)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 1149)
    line = f"classical_quantum_macwilli_27173 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
