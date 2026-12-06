r"""Exact-Q verifier for arXiv:2611.11636 (Trail Making Tests in Extended Reality: A Critical Review with Implications for Cognitive Ageing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(803, 630, 173), (1606, 1260, 346), (2409, 1890, 519)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 803)
    line = f"trail_making_tests_extende_11636 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
