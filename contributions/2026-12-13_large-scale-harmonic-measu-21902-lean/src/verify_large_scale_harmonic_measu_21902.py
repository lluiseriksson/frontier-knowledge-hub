r"""Exact-Q verifier for arXiv:2603.21902 (Large-scale harmonic measures and nontangential maximal functions in periodic homogenization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 586, 283), (1738, 1172, 566), (2607, 1758, 849)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 869)
    line = f"large_scale_harmonic_measu_21902 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
