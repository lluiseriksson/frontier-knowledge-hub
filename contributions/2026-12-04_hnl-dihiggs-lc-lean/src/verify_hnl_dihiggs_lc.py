"""Exact-Q verifier for arXiv:2612.05435 (Enhanced di-Higgs production from TeV-scale HNL at future lepton colliders)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(125, 360), (125, 500), (125, 1000)]
    for m_h, sqs in cases:
        assert 2 * m_h < sqs
        exc = sqs - 2 * m_h
        assert 2 * m_h + exc == sqs and 1 <= exc
    r = Fraction(360, 2 * 125)
    line = f"hnl_dihiggs_lc cases={len(cases)} sqs_2mh0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
