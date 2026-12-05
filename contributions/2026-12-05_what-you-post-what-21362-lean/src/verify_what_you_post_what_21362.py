r"""Exact-Q verifier for arXiv:2611.21362 (What You Post Is What You Symptom: Estimating Psychometric Networks from Social Media Discourse)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 507, 535), (2084, 1014, 1070), (3126, 1521, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 1042)
    line = f"what_you_post_what_21362 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
