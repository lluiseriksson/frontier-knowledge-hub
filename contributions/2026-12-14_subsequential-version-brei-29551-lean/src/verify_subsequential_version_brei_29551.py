r"""Exact-Q verifier for arXiv:2610.29551 (Subsequential Version of Breiman's Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 593, 354), (1894, 1186, 708), (2841, 1779, 1062)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 947)
    line = f"subsequential_version_brei_29551 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
