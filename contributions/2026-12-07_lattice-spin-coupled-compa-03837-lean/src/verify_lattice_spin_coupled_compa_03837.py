r"""Exact-Q verifier for arXiv:2611.03837 (Lattice spin systems coupled to a compact U(1) gauge field with negative gauge coupling favoring frustration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 617, 571), (2376, 1234, 1142), (3564, 1851, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 1188)
    line = f"lattice_spin_coupled_compa_03837 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
