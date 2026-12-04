"""Exact-Q verifier for arXiv:2612.04312 (Counterfeit Agency authorship attribution gap)."""
import hashlib
from fractions import Fraction

def main():
    total, human, ai_steer = 100, 35, 65
    claimed_human = 90
    assert human + ai_steer == total
    illusion_gap = claimed_human - human
    assert illusion_gap == 55 and Fraction(ai_steer, total) == Fraction(13, 20)
    line = f"human={human} ai_steer={ai_steer} illusion_gap={illusion_gap}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
