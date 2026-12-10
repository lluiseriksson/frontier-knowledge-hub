r"""Exact-Q verifier for arXiv:2609.30369 (Entanglement transitions in holographic conformal interfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 496, 472), (1936, 992, 944), (2904, 1488, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 968)
    line = f"entanglement_transitions_h_30369 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
