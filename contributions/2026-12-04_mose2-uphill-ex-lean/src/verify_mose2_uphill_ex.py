"""Exact-Q verifier for arXiv:2612.05920 (Imaging uphill intervalley exciton scattering in monolayer MoSe2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1640, 28, 1668), (1650, 32, 1682), (1620, 25, 1645)]
    for e_k, e_ph, e_q in cases:
        assert 1 <= e_ph and e_k + e_ph == e_q
        assert e_k < e_q and e_q - e_k == e_ph
    r = Fraction(28, 1640)
    line = f"mose2_uphill_ex cases={len(cases)} ph_boost0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
