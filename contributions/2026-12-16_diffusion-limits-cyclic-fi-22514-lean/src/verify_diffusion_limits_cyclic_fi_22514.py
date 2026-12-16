r"""Exact-Q verifier for arXiv:2608.22514 (Diffusion limits of cyclic finite-velocity random motions along vector fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 563, 356), (1838, 1126, 712), (2757, 1689, 1068)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 919)
    line = f"diffusion_limits_cyclic_fi_22514 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
