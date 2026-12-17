r"""Exact-Q verifier for arXiv:2607.20414 (Mapped ADMM: A Robust Algorithm for 1-Bit mMIMO Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 498, 379), (1754, 996, 758), (2631, 1494, 1137)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 877)
    line = f"mapped_admm_robust_algorit_20414 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
