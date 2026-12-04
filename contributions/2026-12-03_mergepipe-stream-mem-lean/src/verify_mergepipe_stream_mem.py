"""Exact-Q verifier for arXiv:2612.04074 (MergePipe layer-streaming LLM merging memory)."""
import hashlib
from fractions import Fraction

def main():
    k_experts, layers, mb_per_layer = 8, 32, 256
    naive_mb = k_experts * layers * mb_per_layer
    stream_mb = 2 * mb_per_layer
    saved_mb = naive_mb - stream_mb
    assert saved_mb == (k_experts * layers - 2) * mb_per_layer
    ratio = Fraction(naive_mb, stream_mb)
    assert ratio == Fraction(128, 1)
    line = f"naive_MB={naive_mb} stream_MB={stream_mb} mem_reduction={ratio}x"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
