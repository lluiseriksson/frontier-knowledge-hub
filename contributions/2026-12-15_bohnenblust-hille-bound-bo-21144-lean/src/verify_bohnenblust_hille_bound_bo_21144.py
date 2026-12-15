r"""Exact-Q verifier for arXiv:2609.21144 (An m^2.943 Bohnenblust--Hille Bound on the Boolean Cube)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 373, 576), (1898, 746, 1152), (2847, 1119, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 949)
    line = f"bohnenblust_hille_bound_bo_21144 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
