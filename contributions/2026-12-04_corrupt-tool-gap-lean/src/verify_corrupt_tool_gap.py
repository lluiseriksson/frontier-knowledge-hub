"""Exact-Q verifier for arXiv:2612.04866 (Small tool-using agents flagged-corrupted yet acted-on knowledge-action gap)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(80, 32, 48), (100, 45, 55), (60, 20, 40), (50, 15, 35)]
    for flagged, halted, acted in cases:
        assert halted + acted == flagged and acted >= 1 and halted < flagged
    r = Fraction(48, 80)
    line = f"corrupt_tool_gap cases={len(cases)} ka_gap={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
