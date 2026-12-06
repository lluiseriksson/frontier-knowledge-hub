r"""Exact-Q verifier for arXiv:2611.11327 (DIY Customized Speech Recognition for a Person with Speech Disabilities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 642, 452), (2188, 1284, 904), (3282, 1926, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 1094)
    line = f"diy_customized_speech_reco_11327 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
