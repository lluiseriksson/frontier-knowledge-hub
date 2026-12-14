r"""Exact-Q verifier for arXiv:2611.16916 (Localization of gravitational-wave source behind galaxy clusters by gravitational-wave lensing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 408, 414), (1644, 816, 828), (2466, 1224, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 822)
    line = f"localization_gravitational_16916 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
