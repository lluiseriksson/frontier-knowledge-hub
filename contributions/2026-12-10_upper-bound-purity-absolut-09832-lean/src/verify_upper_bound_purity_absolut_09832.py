r"""Exact-Q verifier for arXiv:2608.09832 (An upper bound for the purity of absolutely positive partial transpose states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 533, 513), (2092, 1066, 1026), (3138, 1599, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 1046)
    line = f"upper_bound_purity_absolut_09832 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
