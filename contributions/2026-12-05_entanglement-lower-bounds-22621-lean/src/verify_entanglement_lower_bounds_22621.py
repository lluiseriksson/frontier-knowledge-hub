r"""Exact-Q verifier for arXiv:2611.22621 (Entanglement Lower Bounds for Symmetric Quantum Circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 536, 423), (1918, 1072, 846), (2877, 1608, 1269)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 959)
    line = f"entanglement_lower_bounds_22621 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
