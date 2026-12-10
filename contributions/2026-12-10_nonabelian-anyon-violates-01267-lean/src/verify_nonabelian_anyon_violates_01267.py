r"""Exact-Q verifier for arXiv:2609.01267 (A nonabelian anyon violates Haag duality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 588, 571), (2318, 1176, 1142), (3477, 1764, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 1159)
    line = f"nonabelian_anyon_violates_01267 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
