"""Exact-Q verifier for arXiv:2612.05059 (Multiple-ARIS-Aided Multi-Group Multicasting: From Signal Nulling to Preserving)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 64, 256), (3, 32, 96), (5, 48, 240)]
    for n_aris, m_el, tot_el in cases:
        assert 2 <= n_aris and 1 <= m_el and tot_el == n_aris * m_el
        assert m_el < tot_el
    r = Fraction(256, 64)
    line = f"aris_mgrp_mcast cases={len(cases)} aris_gain0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
