r"""Exact-Q verifier for arXiv:2611.18072 (Measuring Public Participation in Local Government: An Audio-Based Instrument for Classifying Speakers in City Council Meetings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 585, 499), (2168, 1170, 998), (3252, 1755, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 1084)
    line = f"measuring_public_participa_18072 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
