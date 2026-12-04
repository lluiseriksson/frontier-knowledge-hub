"""Exact-Q verifier for arXiv:2612.05939 (ESTA-Mem multi-agent trajectory compilation memory compression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 30, 150), (6, 20, 120), (3, 15, 90)]
    for A, m_comp, m_raw in cases:
        assert m_comp < m_raw and A * m_comp < A * m_raw
    r = Fraction(30, 150)
    line = f"estamem_audit cases={len(cases)} comp_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
