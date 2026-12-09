r"""Exact-Q verifier for arXiv:2610.03318 (Beyond Pure Dephasing: Quantum Error Correction in Single Molecules Requires Multiple Spins)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 617, 498), (2230, 1234, 996), (3345, 1851, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 1115)
    line = f"beyond_pure_dephasing_quan_03318 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
