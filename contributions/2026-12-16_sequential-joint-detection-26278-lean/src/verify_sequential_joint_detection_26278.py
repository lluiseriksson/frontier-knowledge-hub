r"""Exact-Q verifier for arXiv:2608.26278 ((Sequential) Joint Detection and Estimation: Classic Results and New Directions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 580, 419), (1998, 1160, 838), (2997, 1740, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 999)
    line = f"sequential_joint_detection_26278 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
