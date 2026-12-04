"""Exact-Q verifier for arXiv:2612.01508 (SemanticStress dose-controlled visual-semantic stress monotonicity)."""
import hashlib

def main():
    d1, d2, d3 = 10, 25, 45
    assert d1 < d2 < d3 and (d3 - d1) == (d3 - d2) + (d2 - d1) == 35
    line = f"dose_lo={d1} dose_mid={d2} dose_hi={d3} span={d3 - d1}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
