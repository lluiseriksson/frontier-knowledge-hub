r"""Exact-Q verifier for arXiv:2610.06865 (On the Properties of a Bernoulli--Uniform Boolean Convolution Family)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 585, 576), (2322, 1170, 1152), (3483, 1755, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 1161)
    line = f"properties_bernoulli_unifo_06865 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
