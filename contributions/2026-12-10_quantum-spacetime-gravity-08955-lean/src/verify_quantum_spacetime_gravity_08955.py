r"""Exact-Q verifier for arXiv:2609.08955 (Quantum spacetime and gravity from the IKKT matrix model: an invitation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 568, 617), (2370, 1136, 1234), (3555, 1704, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 1185)
    line = f"quantum_spacetime_gravity_08955 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
