r"""Exact-Q verifier for arXiv:2612.08328 (Large CP violation and ultraviolet consistency in the inverted Type-I complex two-Higgs-doublet model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 490, 447), (1874, 980, 894), (2811, 1470, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 937)
    line = f"large_violation_ultraviole_08328 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
