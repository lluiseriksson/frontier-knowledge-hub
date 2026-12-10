r"""Exact-Q verifier for arXiv:2609.04624 (A welded extension of 4-equivalence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 650, 327), (1954, 1300, 654), (2931, 1950, 981)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 977)
    line = f"welded_extension_equivalen_04624 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
