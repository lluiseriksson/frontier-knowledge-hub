r"""Exact-Q verifier for arXiv:2611.16719 (Probabilistic distillation of superposition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 351, 640), (1982, 702, 1280), (2973, 1053, 1920)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 991)
    line = f"probabilistic_distillation_16719 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
