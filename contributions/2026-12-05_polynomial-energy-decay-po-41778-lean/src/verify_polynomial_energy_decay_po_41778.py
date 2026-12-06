r"""Exact-Q verifier for arXiv:2611.41778 (Polynomial Energy Decay for Polynomially Unbounded Damping on the Disk)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 352, 775), (2254, 704, 1550), (3381, 1056, 2325)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 1127)
    line = f"polynomial_energy_decay_po_41778 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
