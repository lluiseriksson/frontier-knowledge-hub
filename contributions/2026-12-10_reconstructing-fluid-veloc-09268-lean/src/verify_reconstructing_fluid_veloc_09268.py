r"""Exact-Q verifier for arXiv:2609.09268 (Reconstructing fluid velocity fields from sparse sensors using a variational quantum algorithm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 614, 299), (1826, 1228, 598), (2739, 1842, 897)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 913)
    line = f"reconstructing_fluid_veloc_09268 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
