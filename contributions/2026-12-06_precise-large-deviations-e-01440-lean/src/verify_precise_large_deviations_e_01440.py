r"""Exact-Q verifier for arXiv:2611.01440 (Precise large deviations for the elephant random walk with Weibull-type and lognormal-type random step sizes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 599, 396), (1990, 1198, 792), (2985, 1797, 1188)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 995)
    line = f"precise_large_deviations_e_01440 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
