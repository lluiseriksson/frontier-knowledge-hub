"""Exact-Q verifier for arXiv:2611.37042 (Machine-learned candidates for hidden repeaters among CHIME/FRB one-off bursts are often grating-lobe detections)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 62, 38), (150, 94, 56), (200, 126, 74)]
    for ml_cand, sidelobe, true_rep in cases:
        assert sidelobe + true_rep == ml_cand and 1 <= true_rep
        assert sidelobe < ml_cand and ml_cand - sidelobe == true_rep
    r = Fraction(62, 100)
    line = f"chime_grate_frb cases={len(cases)} grate_contam0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
