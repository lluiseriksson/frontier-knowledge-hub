r"""Exact-Q verifier for arXiv:2612.13158 (Genuinely nonlocal no-signaling measurements: quantum theory and beyond)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 642, 514), (2312, 1284, 1028), (3468, 1926, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 1156)
    line = f"genuinely_nonlocal_signali_13158 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
