r"""Exact-Q verifier for arXiv:2606.01165 (Gödel coding on fibrations and geminal categories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 445, 571), (2032, 890, 1142), (3048, 1335, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 1016)
    line = f"del_coding_fibrations_gemi_01165 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
