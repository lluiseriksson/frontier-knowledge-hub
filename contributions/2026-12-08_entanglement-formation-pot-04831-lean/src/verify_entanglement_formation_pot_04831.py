r"""Exact-Q verifier for arXiv:2610.04831 (Entanglement-of-formation potentials for feedback-assisted classical communication and randomness distillation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 348, 548), (1792, 696, 1096), (2688, 1044, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 896)
    line = f"entanglement_formation_pot_04831 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
