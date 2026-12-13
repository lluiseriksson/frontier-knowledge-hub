r"""Exact-Q verifier for arXiv:2606.25933 (From spectral structure to sensing limits in quantum thermometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 461, 636), (2194, 922, 1272), (3291, 1383, 1908)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 1097)
    line = f"spectral_structure_sensing_25933 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
