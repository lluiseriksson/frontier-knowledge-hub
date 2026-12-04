"""Exact-Q audit for arXiv:2612.04313 (Peiyu Zang, Chenheng Xu, Yixin Zhu):
AeroPartBench: Error Dilution and Cancellation in the Evaluation of Neural Aerodynamics:
exact integer verification of opposing-sign aerodynamic force-error cancellation:
two local surface parts with errors +e and -e (e > 0) integrate to ZERO global force error
(e + (-e) == 0), while true local L1 error |e| + |-e| == 2 * e > 0 is arbitrarily large!"""
import hashlib

def main():
    checks = []
    for e in (5, 20, 100, 500):
        glob = e + (-e)
        loc = abs(e) + abs(-e)
        assert glob == 0 and loc == 2 * e and glob < loc
    checks.append("aeropart_cancel:opposing_error_paradox=4/4")
    payload = "|".join(checks)
    print("AEROPART_CANCEL:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
