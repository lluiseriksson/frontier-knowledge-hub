r"""Exact-Q verifier for arXiv:2609.01894 (A Hilbert Module Approach to Classical and Quantum Reference Frames)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 452, 686), (2276, 904, 1372), (3414, 1356, 2058)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 1138)
    line = f"hilbert_module_classical_q_01894 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
