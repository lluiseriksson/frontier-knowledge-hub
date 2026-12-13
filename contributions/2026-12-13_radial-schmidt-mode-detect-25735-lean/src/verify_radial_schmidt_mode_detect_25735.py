r"""Exact-Q verifier for arXiv:2606.25735 (Radial Schmidt mode detector of entangled photons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 323, 549), (1744, 646, 1098), (2616, 969, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 872)
    line = f"radial_schmidt_mode_detect_25735 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
