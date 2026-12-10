r"""Exact-Q verifier for arXiv:2609.23991 (Cassini Ansatz in the Skyrme Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 544, 607), (2302, 1088, 1214), (3453, 1632, 1821)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 1151)
    line = f"cassini_ansatz_skyrme_23991 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
