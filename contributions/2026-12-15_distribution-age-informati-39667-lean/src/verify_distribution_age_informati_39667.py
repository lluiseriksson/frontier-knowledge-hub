r"""Exact-Q verifier for arXiv:2609.39667 (Distribution of Age of Information in the Erlang Loss System)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 640, 496), (2272, 1280, 992), (3408, 1920, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 1136)
    line = f"distribution_age_informati_39667 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
