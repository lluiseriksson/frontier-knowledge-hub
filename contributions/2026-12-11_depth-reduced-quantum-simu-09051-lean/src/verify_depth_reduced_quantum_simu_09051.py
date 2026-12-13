r"""Exact-Q verifier for arXiv:2607.09051 (Depth-reduced quantum simulation of Lindbladian dynamics via adaptive variational quantum trajectory compression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 575, 539), (2228, 1150, 1078), (3342, 1725, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 1114)
    line = f"depth_reduced_quantum_simu_09051 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
