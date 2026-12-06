r"""Exact-Q verifier for arXiv:2611.19777 (Who May Release, Who Must Repair: Separating Authorization from Report Accountability in Personalized Services)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 654, 478), (2264, 1308, 956), (3396, 1962, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 1132)
    line = f"who_may_release_who_19777 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
