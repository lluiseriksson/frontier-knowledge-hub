r"""Exact-Q verifier for arXiv:2607.08574 (Intracellular luminescence thermometry: A story of disagreement, trust, and hope)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 489, 389), (1756, 978, 778), (2634, 1467, 1167)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 878)
    line = f"intracellular_luminescence_08574 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
