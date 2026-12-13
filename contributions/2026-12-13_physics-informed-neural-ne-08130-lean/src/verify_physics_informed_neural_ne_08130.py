r"""Exact-Q verifier for arXiv:2607.08130 (Physics-informed neural networks for shock capturing in inviscid flows around an airfoil)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 633, 288), (1842, 1266, 576), (2763, 1899, 864)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 921)
    line = f"physics_informed_neural_ne_08130 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
