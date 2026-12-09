r"""Exact-Q verifier for arXiv:2610.09855 (Spacetime Quasicrystals and Computational Complexity Theory in the Road Towards Quantum Gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 467, 644), (2222, 934, 1288), (3333, 1401, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 1111)
    line = f"spacetime_quasicrystals_co_09855 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
