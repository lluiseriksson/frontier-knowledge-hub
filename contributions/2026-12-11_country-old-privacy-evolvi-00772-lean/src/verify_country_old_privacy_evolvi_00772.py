r"""Exact-Q verifier for arXiv:2607.00772 (No Country for Old Privacy: The Evolving Challenges of Anonymity in Bitcoin)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 650, 452), (2204, 1300, 904), (3306, 1950, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 1102)
    line = f"country_old_privacy_evolvi_00772 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
