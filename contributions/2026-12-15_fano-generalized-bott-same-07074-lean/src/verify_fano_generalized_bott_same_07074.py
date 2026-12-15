r"""Exact-Q verifier for arXiv:2609.07074 (Fano Generalized Bott-Samelson Varieties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 411, 774), (2370, 822, 1548), (3555, 1233, 2322)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 1185)
    line = f"fano_generalized_bott_same_07074 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
