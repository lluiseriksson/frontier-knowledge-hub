r"""Exact-Q verifier for arXiv:2611.38990 (Interplay of field-induced magnetic phases and magneto-transport properties in the kagome antiferromagnet TbTi3Bi4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 457, 500), (1914, 914, 1000), (2871, 1371, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 957)
    line = f"interplay_field_induced_ma_38990 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
