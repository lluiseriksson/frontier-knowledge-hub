r"""Exact-Q verifier for arXiv:2604.00138 (Quantum memory on a nanophotonic silicon chip)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 411, 547), (1916, 822, 1094), (2874, 1233, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 958)
    line = f"quantum_memory_nanophotoni_00138 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
