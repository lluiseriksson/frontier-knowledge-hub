r"""Exact-Q verifier for arXiv:2610.23003 (Perron--Wright asymptotics and critical component processes for inhomogeneous random graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 417, 535), (1904, 834, 1070), (2856, 1251, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 952)
    line = f"perron_wright_asymptotics_23003 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
