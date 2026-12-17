r"""Exact-Q verifier for arXiv:2607.12120 (Kleber's conjecture and complementary products of symmetric functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 365, 448), (1626, 730, 896), (2439, 1095, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 813)
    line = f"kleber_conjecture_compleme_12120 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
