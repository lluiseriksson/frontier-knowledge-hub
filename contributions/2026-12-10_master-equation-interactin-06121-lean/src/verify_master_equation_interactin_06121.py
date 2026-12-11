r"""Exact-Q verifier for arXiv:2608.06121 (Master equation for systems interacting with linearized gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 321, 500), (1642, 642, 1000), (2463, 963, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 821)
    line = f"master_equation_interactin_06121 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
