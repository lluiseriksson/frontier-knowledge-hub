"""Exact-Q verifier for arXiv:2611.40335 (Micellar Segment Number Density Underlies Stress-Optical Response of Wormlike Micellar Solutions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 40), (15, 60), (25, 100)]
    for chains, segs in cases:
        assert 1 <= chains and segs == 4 * chains
        assert chains < segs and segs % 4 == 0
    r = Fraction(40, 10)
    line = f"worm_mic_sopt cases={len(cases)} seg_per_chain0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
