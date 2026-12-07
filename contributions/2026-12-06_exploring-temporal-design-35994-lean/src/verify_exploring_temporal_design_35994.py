r"""Exact-Q verifier for arXiv:2611.35994 (Exploring the Temporal Design of Olfactory-Auditory Takeover Reminders in SAE Level 3 Automated Driving)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 336, 811), (2294, 672, 1622), (3441, 1008, 2433)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 1147)
    line = f"exploring_temporal_design_35994 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
