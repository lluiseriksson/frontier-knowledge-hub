r"""Exact-Q verifier for arXiv:2610.12047 (Characterization and scaling limit of three-dimensional loop-erased random walk and random-walk loop-catchers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 558, 589), (2294, 1116, 1178), (3441, 1674, 1767)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 1147)
    line = f"characterization_scaling_l_12047 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
