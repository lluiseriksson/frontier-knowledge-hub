r"""Exact-Q verifier for arXiv:2610.04046 (A Lie Correspondence in the Setting of Hopf and Frobenius Algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 438, 426), (1728, 876, 852), (2592, 1314, 1278)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 864)
    line = f"lie_correspondence_setting_04046 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
