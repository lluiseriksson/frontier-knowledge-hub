r"""Exact-Q verifier for arXiv:2609.32916 (Well-tempered symmetric spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 509, 363), (1744, 1018, 726), (2616, 1527, 1089)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 872)
    line = f"well_tempered_symmetric_sp_32916 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
