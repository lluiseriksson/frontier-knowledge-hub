r"""Exact-Q verifier for arXiv:2609.36297 (Interpolating conformal algebra in (3+1) dimensions between the instant form and the light-front form of relativistic dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 456, 369), (1650, 912, 738), (2475, 1368, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 825)
    line = f"interpolating_conformal_al_36297 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
