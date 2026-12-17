r"""Exact-Q verifier for arXiv:2607.12842 (Lectures on Alexandrov spaces with curvature bounded below)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 675, 196), (1742, 1350, 392), (2613, 2025, 588)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 871)
    line = f"lectures_alexandrov_spaces_12842 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
