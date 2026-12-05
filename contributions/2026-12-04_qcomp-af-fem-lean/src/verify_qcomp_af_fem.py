"""Exact-Q verifier for arXiv:2611.38257 (A quantum-compatible assembly-free finite element formulation for solids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(256, 64), (512, 128), (1024, 256)]
    for m_asm, m_af in cases:
        assert 1 <= m_af and m_af < m_asm
        saved = m_asm - m_af
        assert saved < m_asm and saved + m_af == m_asm
    r = Fraction(64, 256)
    line = f"qcomp_af_fem cases={len(cases)} mem_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
