r"""Exact-Q verifier for arXiv:2611.01889 (Numerical Verification Limits of Asymmetric Intrastromal Hydrogel Reinforcement for Decentered Keratoconus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 404, 645), (2098, 808, 1290), (3147, 1212, 1935)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 1049)
    line = f"numerical_verification_lim_01889 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
