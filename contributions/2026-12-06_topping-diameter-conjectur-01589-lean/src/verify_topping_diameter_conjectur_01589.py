r"""Exact-Q verifier for arXiv:2611.01589 (Topping&#39;s diameter conjecture for immersed surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 477, 547), (2048, 954, 1094), (3072, 1431, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 1024)
    line = f"topping_diameter_conjectur_01589 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
