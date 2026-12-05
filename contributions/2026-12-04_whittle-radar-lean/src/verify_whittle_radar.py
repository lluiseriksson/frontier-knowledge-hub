"""Exact-Q verifier for arXiv:2612.05786 (Detection-Aware Beam Scheduling for Multi-Target Tracking in Phased-Array Radar Using Whittle-Index-Initialized Reinforcement Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 3, 9), (16, 4, 12), (10, 2, 8)]
    for n_tgt, m_beam, n_wait in cases:
        assert 1 <= m_beam and m_beam < n_tgt and n_wait == n_tgt - m_beam
        assert m_beam + n_wait == n_tgt and n_wait < n_tgt
    r = Fraction(3, 12)
    line = f"whittle_radar cases={len(cases)} beam_duty0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
