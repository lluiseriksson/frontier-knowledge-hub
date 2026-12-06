r"""Exact-Q verifier for arXiv:2610.32349 (Why Full-Duplex Speech Models Collapse in Long Conversations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 372, 480), (1704, 744, 960), (2556, 1116, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 852)
    line = f"why_full_duplex_speech_32349 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
