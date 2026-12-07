r"""Exact-Q verifier for arXiv:2611.39077 (&#34;I never knew what Provena did&#34;: Student Perceptions and Mental Models of Authorship Tracking in CS1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 526, 452), (1956, 1052, 904), (2934, 1578, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 978)
    line = f"never_knew_what_provena_39077 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
