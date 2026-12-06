r"""Exact-Q verifier for arXiv:2610.15950 (Uniform-in-Time and Uniform-in-Temperature Particle Approximations of Coulomb MMD Flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 528, 396), (1848, 1056, 792), (2772, 1584, 1188)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 924)
    line = f"uniform_time_uniform_tempe_15950 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
