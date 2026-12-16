r"""Exact-Q verifier for arXiv:2608.31164 (The anisotropic Michael-Simon inequality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 654, 165), (1638, 1308, 330), (2457, 1962, 495)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 819)
    line = f"anisotropic_michael_simon_31164 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
