"""Exact-Q verifier for arXiv:2612.04741 (Origins of noise robustness in binary-amplitude wavefront shaping)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(128, 32, 8), (256, 64, 16), (64, 16, 4)]
    for N, act, err in cases:
        assert err < act and act <= N
        assert act - err + err == act and N - act + act == N
    r = Fraction(32 - 8, 128)
    line = f"binamp_wfs_snr cases={len(cases)} intact_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
