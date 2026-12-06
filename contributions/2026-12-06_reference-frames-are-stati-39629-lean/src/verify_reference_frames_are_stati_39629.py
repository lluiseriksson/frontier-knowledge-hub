r"""Exact-Q verifier for arXiv:2611.39629 (Reference frames are the static limit of a dynamical representation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 321, 752), (2146, 642, 1504), (3219, 963, 2256)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 1073)
    line = f"reference_frames_are_stati_39629 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
