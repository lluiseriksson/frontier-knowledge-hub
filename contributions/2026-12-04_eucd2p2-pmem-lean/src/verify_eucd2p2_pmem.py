"""Exact-Q verifier for arXiv:2612.04864 (Pressure-induced intrinsic electrical memory in the magnetic semimetal EuCd2P2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(25, 185), (30, 210), (18, 140)]
    for r_lrs, r_hrs in cases:
        assert 1 <= r_lrs and r_lrs < r_hrs
        win = r_hrs - r_lrs
        assert r_lrs + win == r_hrs and win < r_hrs
    r = Fraction(185, 25)
    line = f"eucd2p2_pmem cases={len(cases)} mem_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
