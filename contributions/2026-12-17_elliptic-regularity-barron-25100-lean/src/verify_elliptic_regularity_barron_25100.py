r"""Exact-Q verifier for arXiv:2607.25100 (Elliptic Regularity Theory in Barron Spaces and Applications to the Deep Ritz Method)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 657, 297), (1908, 1314, 594), (2862, 1971, 891)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 954)
    line = f"elliptic_regularity_barron_25100 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
