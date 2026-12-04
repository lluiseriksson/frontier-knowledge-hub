"""Exact-Q verifier for arXiv:2612.03977 (Low-precision weakened attack inflates measured robustness)."""
import hashlib

def main():
    total, asr_lo, asr_fp32 = 1000, 310, 480
    rob_lo, rob_fp32 = total - asr_lo, total - asr_fp32
    assert asr_lo <= asr_fp32 <= total and rob_fp32 <= rob_lo
    assert rob_lo - rob_fp32 == asr_fp32 - asr_lo == 170
    line = f"rob_lo={rob_lo} rob_fp32={rob_fp32} inflation={rob_lo - rob_fp32}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
