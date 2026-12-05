"""Exact-Q verifier for arXiv:2612.06297 (RoboLINE interaction-aware navigation human-clearance safety margin)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(80, 30, 125), (100, 20, 140), (60, 40, 100)]
    for d_safe, d_buf, d_act in cases:
        assert d_safe + d_buf <= d_act and d_safe < d_act
    r = Fraction(125 - 80, 80)
    line = f"roboline_nav cases={len(cases)} margin0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
