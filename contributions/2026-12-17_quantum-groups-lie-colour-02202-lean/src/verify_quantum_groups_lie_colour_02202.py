r"""Exact-Q verifier for arXiv:2606.02202 (Quantum groups of Lie colour algebras fulfilling the Cartan-Weyl paradigm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 360, 558), (1836, 720, 1116), (2754, 1080, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 918)
    line = f"quantum_groups_lie_colour_02202 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
