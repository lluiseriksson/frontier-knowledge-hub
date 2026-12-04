"""Exact-Q verifier for arXiv:2612.02884 (Sticky-tools multi-stage adoption funnel attrition)."""
import hashlib
from fractions import Fraction

def main():
    pc, ps, pe = Fraction(4, 5), Fraction(1, 2), Fraction(1, 4)
    end_to_end = pc * ps * pe
    assert end_to_end == Fraction(1, 10) <= min(pc, ps, pe)
    line = f"stages=({pc},{ps},{pe}) end_to_end={end_to_end}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
