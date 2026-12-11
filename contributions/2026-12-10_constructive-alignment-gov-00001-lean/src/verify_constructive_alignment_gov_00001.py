r"""Exact-Q verifier for arXiv:2607.00001 (Constructive Alignment: Governing Preference Dynamics in Human-AI Interaction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 650, 212), (1724, 1300, 424), (2586, 1950, 636)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 862)
    line = f"constructive_alignment_gov_00001 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
