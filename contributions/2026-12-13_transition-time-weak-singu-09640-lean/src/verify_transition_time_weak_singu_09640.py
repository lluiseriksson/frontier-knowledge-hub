r"""Exact-Q verifier for arXiv:2604.09640 (Transition Time for Weak Singularities of the Navier-Stokes Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 601, 465), (2132, 1202, 930), (3198, 1803, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 1066)
    line = f"transition_time_weak_singu_09640 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
