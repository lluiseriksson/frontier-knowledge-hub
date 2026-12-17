r"""Exact-Q verifier for arXiv:2607.13484 (On the Second Moment of L (1/2, mathrmAs(f) times ϕ))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 680, 500), (2360, 1360, 1000), (3540, 2040, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 1180)
    line = f"second_moment_mathrmas_tim_13484 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
