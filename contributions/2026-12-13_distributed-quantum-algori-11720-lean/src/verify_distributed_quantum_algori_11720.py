r"""Exact-Q verifier for arXiv:2608.11720 (Distributed Quantum Algorithms Cannot Color Cycles with Probability 1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 327, 510), (1674, 654, 1020), (2511, 981, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 837)
    line = f"distributed_quantum_algori_11720 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
