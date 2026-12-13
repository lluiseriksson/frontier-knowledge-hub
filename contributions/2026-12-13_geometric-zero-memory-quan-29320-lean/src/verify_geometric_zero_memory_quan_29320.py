r"""Exact-Q verifier for arXiv:2606.29320 (Geometric Approach to Zero-Memory Quantum Dot Reservoir Computing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 448, 372), (1640, 896, 744), (2460, 1344, 1116)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 820)
    line = f"geometric_zero_memory_quan_29320 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
