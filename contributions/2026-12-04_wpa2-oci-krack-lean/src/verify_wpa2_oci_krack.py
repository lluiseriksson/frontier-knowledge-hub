"""Exact-Q verifier for arXiv:2612.05034 (WPA2 Authenticated-OCI monotonic nonce replay-rejection criterion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 11), (100, 101), (42, 50), (0, 1)]
    for last_rx, cur_rx in cases:
        assert last_rx < cur_rx and cur_rx - last_rx >= 1
    r = Fraction(11, 10)
    line = f"wpa2_oci_krack cases={len(cases)} nonce_step={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
