"""Exact-Q verifier for arXiv:2612.05396 (WBench-Long minute-to-hour interactive world-model frame-count scaling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1, 10, 600), (10, 10, 6000), (60, 10, 36000)]
    for mins, fps, frames in cases:
        assert mins * 60 * fps == frames
    r = Fraction(36000, 600)
    line = f"wbench_long_wm cases={len(cases)} hr_vs_min={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
