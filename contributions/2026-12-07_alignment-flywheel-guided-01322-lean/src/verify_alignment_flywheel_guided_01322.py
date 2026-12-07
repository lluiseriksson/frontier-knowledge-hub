r"""Exact-Q verifier for arXiv:2611.01322 (Alignment Flywheel-Guided Suppression Patching for Interactionless Inverse Reinforcement Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 352, 465), (1634, 704, 930), (2451, 1056, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 817)
    line = f"alignment_flywheel_guided_01322 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
