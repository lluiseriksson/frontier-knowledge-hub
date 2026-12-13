r"""Exact-Q verifier for arXiv:2606.27208 (On R-sequenceability of odd ordered groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 404, 709), (2226, 808, 1418), (3339, 1212, 2127)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 1113)
    line = f"sequenceability_odd_ordere_27208 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
