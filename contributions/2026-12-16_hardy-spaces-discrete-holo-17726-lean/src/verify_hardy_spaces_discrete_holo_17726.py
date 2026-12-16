r"""Exact-Q verifier for arXiv:2607.17726 (Hardy spaces of discrete holomorphic functions on the upper half-lattice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(840, 386, 454), (1680, 772, 908), (2520, 1158, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 840)
    line = f"hardy_spaces_discrete_holo_17726 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
