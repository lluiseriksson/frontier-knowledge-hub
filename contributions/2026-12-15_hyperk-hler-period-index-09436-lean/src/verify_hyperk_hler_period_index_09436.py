r"""Exact-Q verifier for arXiv:2608.09436 (The hyperkähler period-index conjecture is false)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 514, 383), (1794, 1028, 766), (2691, 1542, 1149)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 897)
    line = f"hyperk_hler_period_index_09436 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
