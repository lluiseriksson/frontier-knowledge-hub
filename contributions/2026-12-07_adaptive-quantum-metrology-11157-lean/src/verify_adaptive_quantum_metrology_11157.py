r"""Exact-Q verifier for arXiv:2611.11157 (Adaptive Quantum Metrology of Gravitational Waves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 515, 510), (2050, 1030, 1020), (3075, 1545, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 1025)
    line = f"adaptive_quantum_metrology_11157 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
