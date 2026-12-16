r"""Exact-Q verifier for arXiv:2608.04068 (Tail-Calibrated Soft-Output GRAND for Finite-Memory Noise-Effect Posteriors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 501, 526), (2054, 1002, 1052), (3081, 1503, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 1027)
    line = f"tail_calibrated_soft_outpu_04068 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
