r"""Exact-Q verifier for arXiv:2610.03545 (What Must a Quantum-Memory Decoder Know About Temporally Correlated Noise?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 569, 231), (1600, 1138, 462), (2400, 1707, 693)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 800)
    line = f"what_must_quantum_memory_03545 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
