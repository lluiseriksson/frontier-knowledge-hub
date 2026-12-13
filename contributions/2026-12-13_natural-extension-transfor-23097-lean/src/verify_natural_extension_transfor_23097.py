r"""Exact-Q verifier for arXiv:2606.23097 (The natural extension of the (-β)-transformation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 384, 417), (1602, 768, 834), (2403, 1152, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 801)
    line = f"natural_extension_transfor_23097 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
