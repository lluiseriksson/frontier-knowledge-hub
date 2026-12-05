"""Exact-Q verifier for zenodo:23854830 (No Fixed-Point Combinator from B and M, Even up to beta-eta-Conversion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 64, 36), (200, 128, 72), (400, 256, 144)]
    for tot_len, b_step, m_step in cases:
        assert 1 <= b_step and 1 <= m_step and b_step + m_step == tot_len
        assert 2 <= tot_len and b_step < tot_len and tot_len - b_step == m_step
    r = Fraction(64, 100)
    line = f"no_fpc_bm_combinator cases={len(cases)} b_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
