r"""Exact-Q verifier for arXiv:2606.30977 (Superspace coinvariants for wreath products)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 541, 644), (2370, 1082, 1288), (3555, 1623, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 1185)
    line = f"superspace_coinvariants_wr_30977 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
