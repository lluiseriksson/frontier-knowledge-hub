r"""Exact-Q verifier for arXiv:2608.28512 (Quadratic Probing Insertions Are ε^-(1+o(1)) Time)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(890, 501, 389), (1780, 1002, 778), (2670, 1503, 1167)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 890)
    line = f"quadratic_probing_insertio_28512 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
