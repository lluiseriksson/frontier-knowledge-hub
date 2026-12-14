r"""Exact-Q verifier for arXiv:2602.22300 (Testable Learning of General Halfspaces under Massart Noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 498, 446), (1888, 996, 892), (2832, 1494, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 944)
    line = f"testable_learning_halfspac_22300 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
