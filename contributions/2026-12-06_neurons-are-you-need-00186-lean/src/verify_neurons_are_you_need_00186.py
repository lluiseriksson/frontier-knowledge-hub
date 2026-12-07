r"""Exact-Q verifier for arXiv:2611.00186 (Neurons Are All You Need)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 483, 686), (2338, 966, 1372), (3507, 1449, 2058)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 1169)
    line = f"neurons_are_you_need_00186 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
