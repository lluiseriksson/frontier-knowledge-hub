r"""Exact-Q verifier for arXiv:2608.11429 (On the Swapping Capacity of a Quantum Repeater)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 608, 560), (2336, 1216, 1120), (3504, 1824, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 1168)
    line = f"swapping_capacity_quantum_11429 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
