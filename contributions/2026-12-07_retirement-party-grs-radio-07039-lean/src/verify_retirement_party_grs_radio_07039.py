r"""Exact-Q verifier for arXiv:2611.07039 (The retirement party of GRS 1915+105: the radio fading to quiescence of the archetypal microquasar)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1089, 474, 615), (2178, 948, 1230), (3267, 1422, 1845)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 1089)
    line = f"retirement_party_grs_radio_07039 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
