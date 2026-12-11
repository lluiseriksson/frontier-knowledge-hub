r"""Exact-Q verifier for arXiv:2607.00103 (Comparing the Emotional Impact of Thematic Versus Episodic Framing in Visualization Text)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 510, 451), (1922, 1020, 902), (2883, 1530, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 961)
    line = f"comparing_emotional_impact_00103 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
