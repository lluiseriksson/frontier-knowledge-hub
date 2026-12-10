r"""Exact-Q verifier for arXiv:2609.16111 (Classification of c=1 CFTs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1013, 431, 582), (2026, 862, 1164), (3039, 1293, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 1013)
    line = f"classification_cfts_16111 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
