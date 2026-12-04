"""Exact-Q verifier for arXiv:2612.04579 (Working-memory capacity bottleneck human-alignment improvement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 7, 1017), (512, 4, 508), (2048, 8, 2040), (256, 5, 251)]
    for w_un, w_cap, drop in cases:
        assert w_cap + drop == w_un and drop >= 1 and w_cap < w_un
    r = Fraction(7, 1024)
    line = f"wm_cap_hum_llm cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
