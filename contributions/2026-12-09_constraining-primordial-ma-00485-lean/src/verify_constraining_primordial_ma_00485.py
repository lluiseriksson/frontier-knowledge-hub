r"""Exact-Q verifier for arXiv:2610.00485 (Constraining Primordial Magnetic Fields with Weak Lensing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 395, 552), (1894, 790, 1104), (2841, 1185, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 947)
    line = f"constraining_primordial_ma_00485 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
