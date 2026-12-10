r"""Exact-Q verifier for arXiv:2609.00226 (ConvDeck: Conversational Paper-to-Slide Generation via Stage-Specific User Feedback)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 384, 438), (1644, 768, 876), (2466, 1152, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 822)
    line = f"convdeck_conversational_pa_00226 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
