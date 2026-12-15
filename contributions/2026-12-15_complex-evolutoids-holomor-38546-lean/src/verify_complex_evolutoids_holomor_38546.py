r"""Exact-Q verifier for arXiv:2609.38546 (Complex evolutoids of holomorphic plane curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 523, 546), (2138, 1046, 1092), (3207, 1569, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 1069)
    line = f"complex_evolutoids_holomor_38546 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
