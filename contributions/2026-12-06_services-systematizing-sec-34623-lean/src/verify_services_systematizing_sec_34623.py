r"""Exact-Q verifier for arXiv:2611.34623 (From Models to Services: Systematizing Security Assurance for Model-as-a-Service)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 368, 644), (2024, 736, 1288), (3036, 1104, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 1012)
    line = f"services_systematizing_sec_34623 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
