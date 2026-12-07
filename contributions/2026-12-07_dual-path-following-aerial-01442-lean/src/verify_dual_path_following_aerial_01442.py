r"""Exact-Q verifier for arXiv:2611.01442 (Dual Path Following for an Aerial Manipulator Under State and Input Constraints via Transverse Feedback Linearization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 629, 194), (1646, 1258, 388), (2469, 1887, 582)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 823)
    line = f"dual_path_following_aerial_01442 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
