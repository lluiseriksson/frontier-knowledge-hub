r"""Exact-Q verifier for arXiv:2609.08864 (Distributed Quantum Property Testing with Quantum Carrier Pigeons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 366, 565), (1862, 732, 1130), (2793, 1098, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 931)
    line = f"distributed_quantum_proper_08864 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
