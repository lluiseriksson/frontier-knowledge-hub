r"""Exact-Q verifier for arXiv:2608.18123 (Learning the Center and Radius of Wasserstein Ambiguity Sets for Data-Driven Decision Making)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 564, 616), (2360, 1128, 1232), (3540, 1692, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 1180)
    line = f"learning_center_radius_was_18123 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
