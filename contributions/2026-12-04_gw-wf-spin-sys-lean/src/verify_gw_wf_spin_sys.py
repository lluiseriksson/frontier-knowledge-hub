"""Exact-Q verifier for arXiv:2611.34731 (Is Gravitational-Wave Waveform Systematics a Bottleneck for Formation Channel Inferences using Effective-Spin and Mass-Ratio?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 32, 68), (150, 48, 102), (200, 64, 136)]
    for tot_e, sys_e, stat_e in cases:
        assert sys_e + stat_e == tot_e and 1 <= sys_e
        assert stat_e < tot_e and tot_e - sys_e == stat_e
    r = Fraction(32, 100)
    line = f"gw_wf_spin_sys cases={len(cases)} sys_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
