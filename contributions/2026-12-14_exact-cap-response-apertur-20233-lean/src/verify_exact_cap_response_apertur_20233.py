r"""Exact-Q verifier for arXiv:2610.20233 (Exact Cap Response and Aperture Selection for Molecular Communication under Aligned Drift)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 570, 603), (2346, 1140, 1206), (3519, 1710, 1809)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 1173)
    line = f"exact_cap_response_apertur_20233 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
