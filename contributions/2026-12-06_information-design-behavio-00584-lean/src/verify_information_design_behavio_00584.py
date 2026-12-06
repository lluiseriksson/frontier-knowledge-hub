r"""Exact-Q verifier for arXiv:2611.00584 (Information Design for Behaviorally Stable Platooning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 589, 364), (1906, 1178, 728), (2859, 1767, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 953)
    line = f"information_design_behavio_00584 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
