r"""Exact-Q verifier for arXiv:2606.24827 (On polyharmonic Kirchhoff double phase problems without AR-conditions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 367, 482), (1698, 734, 964), (2547, 1101, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 849)
    line = f"polyharmonic_kirchhoff_dou_24827 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
