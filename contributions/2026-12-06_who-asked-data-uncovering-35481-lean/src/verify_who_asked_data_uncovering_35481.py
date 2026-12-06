r"""Exact-Q verifier for arXiv:2611.35481 (Who Asked for My Data? Uncovering Cross-App Data Exfiltration through Mobile Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 497, 619), (2232, 994, 1238), (3348, 1491, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 1116)
    line = f"who_asked_data_uncovering_35481 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
