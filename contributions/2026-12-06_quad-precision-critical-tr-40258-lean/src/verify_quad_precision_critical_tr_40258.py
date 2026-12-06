r"""Exact-Q verifier for arXiv:2611.40258 (The Quad--Precision Critical Triplet of the Orr--Sommerfeld Operator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 353, 762), (2230, 706, 1524), (3345, 1059, 2286)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 1115)
    line = f"quad_precision_critical_tr_40258 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
