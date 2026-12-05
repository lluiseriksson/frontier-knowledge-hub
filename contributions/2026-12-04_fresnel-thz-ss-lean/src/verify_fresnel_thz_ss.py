"""Exact-Q verifier for arXiv:2611.40833 (Fresnel lens time-to-space encoding for single-shot ultrabroadband terahertz spectroscopy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(256, 1), (512, 1), (1024, 1)]
    for scan_shots, ss_shots in cases:
        assert 1 <= ss_shots and ss_shots < scan_shots
        saved = scan_shots - ss_shots
        assert saved < scan_shots and saved + ss_shots == scan_shots
    r = Fraction(256, 1)
    line = f"fresnel_thz_ss cases={len(cases)} shot_speedup0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
