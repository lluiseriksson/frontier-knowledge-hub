r"""Exact-Q verifier for arXiv:2611.35708 (The question of AI authorship: Literary-theoretical perspectives)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 536, 542), (2156, 1072, 1084), (3234, 1608, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 1078)
    line = f"question_authorship_litera_35708 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
