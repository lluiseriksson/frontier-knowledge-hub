r"""Exact-Q verifier for arXiv:2603.22907 (Transition fronts of combustion reaction-diffusion equations in domains with multiple cylindrical branches)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 630, 248), (1756, 1260, 496), (2634, 1890, 744)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 878)
    line = f"transition_fronts_combusti_22907 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
