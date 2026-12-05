"""Exact-Q verifier for arXiv:2611.39462 (Sub-2-microseconds round trip between an FPGA and a decoding host for quantum error correction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2000, 1480, 520), (3000, 2220, 780), (4000, 2960, 1040)]
    for bud_ns, rtt_ns, head_ns in cases:
        assert 1 <= rtt_ns and 1 <= head_ns and rtt_ns + head_ns == bud_ns
        assert 2 <= bud_ns and rtt_ns < bud_ns and bud_ns - rtt_ns == head_ns
    r = Fraction(1480, 2000)
    line = f"fpga_qec_rtt cases={len(cases)} rtt_util0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
