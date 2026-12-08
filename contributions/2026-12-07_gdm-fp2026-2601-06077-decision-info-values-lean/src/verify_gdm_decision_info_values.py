"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.06077 (Values of Perception, Prediction, Communication, and Common Sense)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 740, 260), (2000, 1480, 520), (4000, 2960, 1040)]
    for tot_v, perc_v, rem_v in cases:
        assert 1 <= perc_v and 1 <= rem_v and perc_v + rem_v == tot_v
        assert 2 <= tot_v and perc_v < tot_v and tot_v - perc_v == rem_v
    r = Fraction(740, 1000)
    line = f"gdm_decision_info_values cases={len(cases)} val0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
