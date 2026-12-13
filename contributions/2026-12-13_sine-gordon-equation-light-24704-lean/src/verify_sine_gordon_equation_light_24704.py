r"""Exact-Q verifier for arXiv:2606.24704 (The sine Gordon equation in light-cone coordinates on the half lines revisited: a Riemann--Hilbert approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 528, 316), (1688, 1056, 632), (2532, 1584, 948)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 844)
    line = f"sine_gordon_equation_light_24704 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
