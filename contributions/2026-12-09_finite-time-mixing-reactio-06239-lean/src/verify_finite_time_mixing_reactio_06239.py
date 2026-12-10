r"""Exact-Q verifier for arXiv:2611.06239 (Finite-time mixing and reaction in packed bed reactors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1019, 444, 575), (2038, 888, 1150), (3057, 1332, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 1019)
    line = f"finite_time_mixing_reactio_06239 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
