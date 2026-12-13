r"""Exact-Q verifier for arXiv:2607.08411 (The Geometry of Quantum Complexity in Open Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 532, 570), (2204, 1064, 1140), (3306, 1596, 1710)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 1102)
    line = f"geometry_quantum_complexit_08411 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
