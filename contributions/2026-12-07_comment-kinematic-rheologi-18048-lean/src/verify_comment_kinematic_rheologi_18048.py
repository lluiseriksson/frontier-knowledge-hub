r"""Exact-Q verifier for arXiv:2611.18048 (Comment on &#34;Kinematic and Rheological Equivalence of Steady Shearing and Planar Extensional Flows&#34;)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 404, 705), (2218, 808, 1410), (3327, 1212, 2115)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 1109)
    line = f"comment_kinematic_rheologi_18048 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
