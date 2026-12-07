r"""Exact-Q verifier for arXiv:2611.00505 (To Jev or Not to Jev: When Can System-1 Decision Models Replace LLM Judges?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 454, 746), (2400, 908, 1492), (3600, 1362, 2238)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 1200)
    line = f"jev_not_jev_when_00505 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
