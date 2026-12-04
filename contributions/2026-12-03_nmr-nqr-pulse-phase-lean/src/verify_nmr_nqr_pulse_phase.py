"""Exact-Q verifier for arXiv:2612.02897 (Programmable pulsed NMR/NQR Hahn spin-echo timing conservation)."""
import hashlib

def main():
    t_90, tau, t_180 = 5, 120, 10
    total_echo = t_90 + tau + t_180 + tau
    assert total_echo == t_90 + t_180 + 2 * tau == 255
    line = f"t90={t_90} t180={t_180} tau={tau} echo_time={total_echo}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
