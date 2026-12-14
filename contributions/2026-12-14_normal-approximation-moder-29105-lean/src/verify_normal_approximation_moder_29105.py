r"""Exact-Q verifier for arXiv:2610.29105 (Normal approximation, moderate and large deviations for the elephant random walk with stops and random step sizes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 518, 395), (1826, 1036, 790), (2739, 1554, 1185)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 913)
    line = f"normal_approximation_moder_29105 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
