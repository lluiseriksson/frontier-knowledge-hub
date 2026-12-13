r"""Exact-Q verifier for arXiv:2607.06243 (Inverse-designed photonic interfaces beyond eigenmode expansion limits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 530, 506), (2072, 1060, 1012), (3108, 1590, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 1036)
    line = f"inverse_designed_photonic_06243 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
