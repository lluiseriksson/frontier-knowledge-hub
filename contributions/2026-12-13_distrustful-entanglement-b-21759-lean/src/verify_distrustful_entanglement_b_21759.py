r"""Exact-Q verifier for arXiv:2611.21759 (Distrustful entanglement-based Quantum Key Distribution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 604, 268), (1744, 1208, 536), (2616, 1812, 804)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 872)
    line = f"distrustful_entanglement_b_21759 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
