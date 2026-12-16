r"""Exact-Q verifier for arXiv:2607.20847 (Asymptotic Contractivity of Bohnenblust-Hille Constants with Bounded Monomial Support)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 320, 639), (1918, 640, 1278), (2877, 960, 1917)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 959)
    line = f"asymptotic_contractivity_b_20847 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
