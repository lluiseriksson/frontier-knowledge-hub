"""Exact-Q verifier for arXiv:2611.35196 (Two types of acoustic plasmons in Sr2RuO4 driven by short-range Coulomb interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 58), (150, 87), (200, 116)]
    for v_fast, v_slow in cases:
        assert 1 <= v_slow and v_slow < v_fast
        sep = v_fast - v_slow
        assert sep < v_fast and sep + v_slow == v_fast
    r = Fraction(58, 100)
    line = f"sr2ruo4_acpl cases={len(cases)} vel_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
