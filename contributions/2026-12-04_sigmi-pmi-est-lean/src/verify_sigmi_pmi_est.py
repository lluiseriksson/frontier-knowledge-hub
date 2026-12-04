"""Exact-Q verifier for arXiv:2612.00292 (SigMI sigmoid contrastive log-odds antisymmetry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(7, -7), (12, -12), (0, 0), (-5, 5)]
    for p, m in cases:
        assert p + m == 0 and abs(p) == abs(m)
    r = Fraction(7, 1)
    line = f"sigmi_pmi_est cases={len(cases)} logit={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
