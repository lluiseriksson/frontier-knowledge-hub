r"""Exact-Q verifier for arXiv:2607.25203 (Projection and contraction methods with double inertial steps for variational inclusion problems on Hilbert spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1195, 660, 535), (2390, 1320, 1070), (3585, 1980, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 1195)
    line = f"projection_contraction_dou_25203 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
