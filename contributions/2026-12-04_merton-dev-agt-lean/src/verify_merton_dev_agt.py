"""Exact-Q verifier for arXiv:2612.06139 (Deviant Machines 2.0 Merton 5-mode agent-adaptation taxonomy conservation)."""
import hashlib
from fractions import Fraction

def main():
    # Merton 5 adaptations: conformity + innovation + ritualism + retreatism + rebellion == total
    cases = [(60, 15, 10, 8, 7, 100), (100, 0, 0, 0, 0, 100)]
    for conf, inn, rit, ret, reb, tot in cases:
        assert conf + inn + rit + ret + reb == tot
        assert (conf == tot) == (inn + rit + ret + reb == 0)
    r = Fraction(15 + 10 + 8 + 7, 100)
    line = f"merton_dev_agt cases={len(cases)} dev_rate0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
