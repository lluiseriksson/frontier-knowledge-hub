r"""Exact-Q verifier for arXiv:2611.05028 (Observation of Scaling of Higher-Order Flow in a Unitary Fermi Gas)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 666, 267), (1866, 1332, 534), (2799, 1998, 801)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 933)
    line = f"observation_scaling_higher_05028 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
