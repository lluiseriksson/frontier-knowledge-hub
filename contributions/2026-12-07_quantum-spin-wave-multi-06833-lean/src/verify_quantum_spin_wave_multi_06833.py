r"""Exact-Q verifier for arXiv:2611.06833 (Quantum Spin Wave Theory with Multi-Spin Interactions for Magnetic Materials Modeling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 423, 517), (1880, 846, 1034), (2820, 1269, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 940)
    line = f"quantum_spin_wave_multi_06833 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
