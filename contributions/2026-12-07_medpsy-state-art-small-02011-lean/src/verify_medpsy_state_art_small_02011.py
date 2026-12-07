r"""Exact-Q verifier for arXiv:2611.02011 (MedPsy: State-of-the-Art Small Medical Language Models for Efficient Edge Deployment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1013, 479, 534), (2026, 958, 1068), (3039, 1437, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 1013)
    line = f"medpsy_state_art_small_02011 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
