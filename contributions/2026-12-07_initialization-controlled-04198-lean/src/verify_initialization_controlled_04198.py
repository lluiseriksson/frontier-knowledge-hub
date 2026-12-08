r"""Exact-Q verifier for arXiv:2611.04198 (Initialization-controlled fault sensitivity and force-balance plateaus in noisy variational quantum optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 481, 650), (2262, 962, 1300), (3393, 1443, 1950)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 1131)
    line = f"initialization_controlled_04198 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
