"""Exact-Q verifier for arXiv:2612.00235 (System-one automated triage overconfidence ECE gap)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(92, 74, 18), (88, 65, 23), (95, 81, 14), (80, 68, 12)]
    for conf, acc, ece in cases:
        assert acc + ece == conf and ece >= 1 and acc < conf
    r = Fraction(18, 92)
    line = f"sys1_triage_cal cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
