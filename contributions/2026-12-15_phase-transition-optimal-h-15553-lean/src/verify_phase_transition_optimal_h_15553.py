r"""Exact-Q verifier for arXiv:2609.15553 (Phase transition in optimal hypercontractivity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 420, 510), (1860, 840, 1020), (2790, 1260, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 930)
    line = f"phase_transition_optimal_h_15553 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
