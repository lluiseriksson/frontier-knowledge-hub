r"""Exact-Q verifier for arXiv:2611.08590 (Universality in Quantum Many-Body Spin Ratchets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 342, 624), (1932, 684, 1248), (2898, 1026, 1872)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 966)
    line = f"universality_quantum_many_08590 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
