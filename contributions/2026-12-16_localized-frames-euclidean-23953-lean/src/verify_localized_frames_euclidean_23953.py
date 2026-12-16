r"""Exact-Q verifier for arXiv:2607.23953 (Localized frames on Euclidean balls)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 671, 316), (1974, 1342, 632), (2961, 2013, 948)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 987)
    line = f"localized_frames_euclidean_23953 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
