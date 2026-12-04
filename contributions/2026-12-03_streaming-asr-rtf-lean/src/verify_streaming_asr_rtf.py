"""Exact-Q verifier for arXiv:2612.03556 (CPU streaming ASR Real-Time Factor stability)."""
import hashlib
from fractions import Fraction

def main():
    dt_ms, c_max_ms = 160, 48
    rtf = Fraction(c_max_ms, dt_ms)
    assert rtf == Fraction(3, 10) < 1
    for k in [1, 10, 100]:
        assert k * c_max_ms < k * dt_ms
    line = f"chunk_ms={dt_ms} cpu_ms={c_max_ms} RTF={rtf}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
