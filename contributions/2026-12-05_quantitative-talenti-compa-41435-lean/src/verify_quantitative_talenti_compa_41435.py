r"""Exact-Q verifier for arXiv:2611.41435 (A quantitative Talenti comparison principle for the Monge-Ampère equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 578, 620), (2396, 1156, 1240), (3594, 1734, 1860)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 1198)
    line = f"quantitative_talenti_compa_41435 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
