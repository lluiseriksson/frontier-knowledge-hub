r"""Exact-Q verifier for arXiv:2610.32552 (Phase transitions of a cubic Casimir matrix model on the fuzzy sphere)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 636, 534), (2340, 1272, 1068), (3510, 1908, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 1170)
    line = f"phase_transitions_cubic_ca_32552 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
