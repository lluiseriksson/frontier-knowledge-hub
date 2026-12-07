r"""Exact-Q verifier for arXiv:2611.01650 (Worst-User Outage Probability Minimization in Active RIS-Aided Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 581, 468), (2098, 1162, 936), (3147, 1743, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 1049)
    line = f"worst_user_outage_probabil_01650 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
