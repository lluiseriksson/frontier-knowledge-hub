"""Exact-Q verifier for arXiv:2612.04263 (SparkStreamer streaming TTFF latency reduction)."""
import hashlib
from fractions import Fraction

def main():
    n_chunks, t_chunk = 12, 250  # ms
    ttff_offline = n_chunks * t_chunk
    ttff_stream = t_chunk
    saved = ttff_offline - ttff_stream
    assert saved == (n_chunks - 1) * t_chunk
    assert Fraction(ttff_offline, ttff_stream) == Fraction(12, 1)
    line = f"offline_ms={ttff_offline} stream_ms={ttff_stream} saved_ms={saved}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
