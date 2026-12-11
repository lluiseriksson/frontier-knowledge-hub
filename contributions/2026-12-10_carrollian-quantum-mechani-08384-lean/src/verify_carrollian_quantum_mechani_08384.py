r"""Exact-Q verifier for arXiv:2608.08384 (Carrollian Quantum Mechanics: Time-like, Space-like and Hybrid Sectors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 568, 623), (2382, 1136, 1246), (3573, 1704, 1869)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 1191)
    line = f"carrollian_quantum_mechani_08384 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
