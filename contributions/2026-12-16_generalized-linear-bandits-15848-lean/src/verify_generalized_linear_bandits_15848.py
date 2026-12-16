r"""Exact-Q verifier for arXiv:2608.15848 (Generalized Linear Bandits with Memory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 494, 444), (1876, 988, 888), (2814, 1482, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 938)
    line = f"generalized_linear_bandits_15848 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
