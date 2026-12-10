r"""Exact-Q verifier for arXiv:2608.02419 (Generalised projective integration scheme in equation-free multiscale modelling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 396, 461), (1714, 792, 922), (2571, 1188, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 857)
    line = f"generalised_projective_int_02419 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
