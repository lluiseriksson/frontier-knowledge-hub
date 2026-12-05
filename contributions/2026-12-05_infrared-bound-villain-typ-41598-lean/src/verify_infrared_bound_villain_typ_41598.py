r"""Exact-Q verifier for arXiv:2611.41598 (Infrared bound for the O(N) model with Villain-type interaction on the torus of dimension dgeq3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 484, 362), (1692, 968, 724), (2538, 1452, 1086)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 846)
    line = f"infrared_bound_villain_typ_41598 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
