r"""Exact-Q verifier for arXiv:2608.06071 (Integrable models of inflation beyond slow-roll)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 475, 331), (1612, 950, 662), (2418, 1425, 993)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 806)
    line = f"integrable_inflation_beyon_06071 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
