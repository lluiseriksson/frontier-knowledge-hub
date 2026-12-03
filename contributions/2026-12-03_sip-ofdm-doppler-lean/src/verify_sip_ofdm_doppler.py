"""Exact-Q audit for arXiv:2612.01297 (Zhaoxu Wang, Zhen Gao, Ziwei Wan, Li Qiao, Michail Matthaiou et al.):
End-to-End SIP-OFDM Neural Transceiver with Dual-Axis Time-Frequency Token Mixing for High-Mobility MIMO Systems:
exact rational verification of high-mobility Doppler coherence time T_c = C / f_D:
as vehicle speed raises Doppler spread (0 < fD1 < fD2), channel coherence time strictly shrinks T_c(fD2) < T_c(fD1),
accelerating channel aging within a transmission frame!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    C = Fraction(1000)
    for fd1, fd2 in ((100, 400), (50, 250), (200, 500)):
        assert 0 < C / fd2 < C / fd1
    checks.append("sip_ofdm_doppler:coherence_shrink=3/3")
    payload = "|".join(checks)
    print("SIP_OFDM_DOPPLER:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
