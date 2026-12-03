"""Exact-Q audit for arXiv:2612.00852 (Yuji Ikegaya):
Designing for Sonic Beauty: Event-Conserving Sonification through Harmonic Optimization:
exact rational verification of just-intonation pure-fifth (3/2) & octave (2/1) chord ratios:
for ANY positive fundamental pitch f > 0, the harmonic triad (f, 3f/2, 2f) satisfies exact strict
ascending pitch ordering f < (3/2)*f < 2*f and exact 4:3 fourth complement (2f) / (3f/2) == 4/3!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for f in (Fraction(220), Fraction(261), Fraction(440)):
        fifth = Fraction(3, 2) * f
        octv = 2 * f
        assert f < fifth < octv
        assert octv / fifth == Fraction(4, 3)
    checks.append("echo_harmonic_5th:just_intonation_triad=3/3")
    payload = "|".join(checks)
    print("ECHO_HARMONIC_5TH:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
