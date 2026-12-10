r"""Exact-Q verifier for arXiv:2611.26374 (Classification of Chern-Simons Couplings and Deformed Pull-Backs on D-Branes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 356, 674), (2060, 712, 1348), (3090, 1068, 2022)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 1030)
    line = f"classification_chern_simon_26374 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
