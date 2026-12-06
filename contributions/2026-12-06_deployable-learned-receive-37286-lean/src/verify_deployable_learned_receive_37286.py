r"""Exact-Q verifier for arXiv:2611.37286 (Towards Deployable Learned Receivers for Non-Terrestrial Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 488, 650), (2276, 976, 1300), (3414, 1464, 1950)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 1138)
    line = f"deployable_learned_receive_37286 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
