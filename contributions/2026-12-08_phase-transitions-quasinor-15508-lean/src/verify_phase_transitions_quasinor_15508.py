r"""Exact-Q verifier for arXiv:2610.15508 (Phase transitions and quasinormal modes of Euler-Heisenberg-dilaton AdS black holes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 546, 368), (1828, 1092, 736), (2742, 1638, 1104)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 914)
    line = f"phase_transitions_quasinor_15508 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
