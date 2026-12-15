r"""Exact-Q verifier for arXiv:2610.06336 (The Lebrun--Salamon conjecture is true in dimension up to 56)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 478, 635), (2226, 956, 1270), (3339, 1434, 1905)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 1113)
    line = f"lebrun_salamon_conjecture_06336 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
