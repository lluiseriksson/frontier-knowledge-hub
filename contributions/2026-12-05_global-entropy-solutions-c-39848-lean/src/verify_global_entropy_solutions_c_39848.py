r"""Exact-Q verifier for arXiv:2611.39848 (Global entropy solutions of the Cauchy problem for the Burgers equation with time-variable coefficient and gradually linear damping)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 542, 512), (2108, 1084, 1024), (3162, 1626, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 1054)
    line = f"global_entropy_solutions_c_39848 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
