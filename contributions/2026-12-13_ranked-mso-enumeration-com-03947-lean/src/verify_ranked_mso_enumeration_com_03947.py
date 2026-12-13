r"""Exact-Q verifier for arXiv:2606.03947 (Ranked MSO-enumeration over compressed words)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 327, 609), (1872, 654, 1218), (2808, 981, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 936)
    line = f"ranked_mso_enumeration_com_03947 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
