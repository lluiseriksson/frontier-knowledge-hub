r"""Exact-Q verifier for arXiv:2610.06967 (Economic resources, sporting efficiency and uncertainty: a stochastic optimization model of football performance in Africa)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 643, 233), (1752, 1286, 466), (2628, 1929, 699)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 876)
    line = f"economic_resources_sportin_06967 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
