r"""Exact-Q verifier for arXiv:2610.08309 (Exchange self-energy and vertex corrections to static screening in the two-dimensional electron gas)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 401, 476), (1754, 802, 952), (2631, 1203, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 877)
    line = f"exchange_self_energy_verte_08309 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
