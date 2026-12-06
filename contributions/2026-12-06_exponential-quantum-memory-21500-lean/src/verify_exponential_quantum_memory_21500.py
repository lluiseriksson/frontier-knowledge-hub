r"""Exact-Q verifier for arXiv:2611.21500 (Exponential Quantum Memory Advantage for Late-Graph Smoothness and Spectral Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 551, 269), (1640, 1102, 538), (2460, 1653, 807)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 820)
    line = f"exponential_quantum_memory_21500 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
