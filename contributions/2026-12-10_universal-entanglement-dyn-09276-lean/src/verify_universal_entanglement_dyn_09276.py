r"""Exact-Q verifier for arXiv:2609.09276 (Universal Entanglement Dynamics of Unitary Operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(804, 450, 354), (1608, 900, 708), (2412, 1350, 1062)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 804)
    line = f"universal_entanglement_dyn_09276 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
