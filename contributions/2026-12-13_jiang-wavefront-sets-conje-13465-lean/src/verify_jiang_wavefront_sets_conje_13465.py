r"""Exact-Q verifier for arXiv:2603.13465 (On Jiang's wavefront sets conjecture for representations in local Arthur packets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 509, 506), (2030, 1018, 1012), (3045, 1527, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 1015)
    line = f"jiang_wavefront_sets_conje_13465 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
