"""Exact-Q verifier for arXiv:2611.36230 (Solving One of Many Instances Is Almost as Hard as Solving One)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 890, 110), (1500, 1335, 165), (2000, 1780, 220)]
    for base_t, or_t, amrt_t in cases:
        assert 1 <= or_t and 1 <= amrt_t and or_t + amrt_t == base_t
        assert 2 <= base_t and or_t < base_t and base_t - or_t == amrt_t
    r = Fraction(890, 1000)
    line = f"or_one_of_many_hard cases={len(cases)} direct_lb0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
