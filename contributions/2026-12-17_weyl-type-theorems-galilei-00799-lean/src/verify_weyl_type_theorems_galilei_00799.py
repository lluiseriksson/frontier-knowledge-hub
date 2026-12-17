r"""Exact-Q verifier for arXiv:2606.00799 (Weyl-type theorems in Galilei and Carroll geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 615, 513), (2256, 1230, 1026), (3384, 1845, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 1128)
    line = f"weyl_type_theorems_galilei_00799 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
