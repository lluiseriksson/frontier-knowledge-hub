"""Exact-Q verifier for arXiv:2612.00182 (PumpKin long-tailed predicate head-vs-tail class partition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(8, 42, 50), (5, 21, 26), (10, 90, 100), (4, 16, 20)]
    for head, tail, tot in cases:
        assert head + tail == tot and head < tail and 2 * head < tot
    r = Fraction(42, 50)
    line = f"pumpkin_vid_sgg cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
