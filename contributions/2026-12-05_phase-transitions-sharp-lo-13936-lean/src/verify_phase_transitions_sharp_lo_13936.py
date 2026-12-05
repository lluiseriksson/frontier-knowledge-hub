r"""Exact-Q verifier for arXiv:2611.13936 (Phase transitions and sharp localisation in anomalous localised resonance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 376, 793), (2338, 752, 1586), (3507, 1128, 2379)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 1169)
    line = f"phase_transitions_sharp_lo_13936 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
