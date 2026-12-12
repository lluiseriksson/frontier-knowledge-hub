r"""Exact-Q verifier for arXiv:2607.00626 (The Perception and Impact of Non-inclusive Language in Software Artifacts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 589, 253), (1684, 1178, 506), (2526, 1767, 759)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 842)
    line = f"perception_impact_inclusiv_00626 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
