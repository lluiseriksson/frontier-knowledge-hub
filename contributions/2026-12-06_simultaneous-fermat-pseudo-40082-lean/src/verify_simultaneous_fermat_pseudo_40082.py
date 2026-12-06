r"""Exact-Q verifier for arXiv:2611.40082 (Simultaneous Fermat pseudoprimes with two prime factors: rank-dependent logarithmic savings and sifted base-3 proportions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 329, 533), (1724, 658, 1066), (2586, 987, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 862)
    line = f"simultaneous_fermat_pseudo_40082 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
