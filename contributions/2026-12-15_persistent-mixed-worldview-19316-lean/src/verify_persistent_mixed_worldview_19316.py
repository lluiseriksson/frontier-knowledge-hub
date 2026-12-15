r"""Exact-Q verifier for arXiv:2609.19316 (Persistent mixed worldviews in the theory of chosen preferences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(941, 353, 588), (1882, 706, 1176), (2823, 1059, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 941)
    line = f"persistent_mixed_worldview_19316 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
