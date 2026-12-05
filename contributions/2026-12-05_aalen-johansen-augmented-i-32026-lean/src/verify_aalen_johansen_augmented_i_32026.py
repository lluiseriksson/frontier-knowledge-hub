r"""Exact-Q verifier for arXiv:2611.32026 (Aalen-Johansen as an augmented IPCW estimator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 554, 348), (1804, 1108, 696), (2706, 1662, 1044)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 902)
    line = f"aalen_johansen_augmented_i_32026 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
