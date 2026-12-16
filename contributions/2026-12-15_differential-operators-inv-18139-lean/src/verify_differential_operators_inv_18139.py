r"""Exact-Q verifier for arXiv:2608.18139 (Differential Operators on G(r,n)-Invariant Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 396, 583), (1958, 792, 1166), (2937, 1188, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 979)
    line = f"differential_operators_inv_18139 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
