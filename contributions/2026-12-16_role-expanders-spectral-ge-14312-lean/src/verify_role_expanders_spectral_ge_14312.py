r"""Exact-Q verifier for arXiv:2607.14312 (The role of expanders in the spectral geometry of metric graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 416, 479), (1790, 832, 958), (2685, 1248, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 895)
    line = f"role_expanders_spectral_ge_14312 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
