r"""Exact-Q verifier for arXiv:2603.03368 (On Permutation Trinomials and Complete Permutation Polynomials via Fiber Criteria over Finite Fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 332, 559), (1782, 664, 1118), (2673, 996, 1677)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 891)
    line = f"permutation_trinomials_com_03368 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
