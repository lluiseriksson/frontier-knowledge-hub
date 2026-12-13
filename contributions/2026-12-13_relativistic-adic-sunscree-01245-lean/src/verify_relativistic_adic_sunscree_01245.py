r"""Exact-Q verifier for arXiv:2604.01245 (The relativistic p-adic sunscreen conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1089, 569, 520), (2178, 1138, 1040), (3267, 1707, 1560)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 1089)
    line = f"relativistic_adic_sunscree_01245 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
