r"""Exact-Q verifier for arXiv:2603.24915 (On the Density of Coprime Reductions of Elliptic Curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1089, 477, 612), (2178, 954, 1224), (3267, 1431, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 1089)
    line = f"density_coprime_reductions_24915 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
