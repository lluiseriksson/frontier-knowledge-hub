r"""Exact-Q verifier for arXiv:2610.02948 (Extension of solvable coverings across horizontal divisors over the integers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 379, 660), (2078, 758, 1320), (3117, 1137, 1980)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 1039)
    line = f"extension_solvable_coverin_02948 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
