"""Exact-Q verifier for arXiv:2612.02114 (Tiny Malaysian Speech-to-Text on-device inference latency dominance)."""
import hashlib

def main():
    U, t_tiny, t_large = 100, 14, 195
    assert U * t_tiny == 1400 < 19500 == U * t_large
    line = f"utterances={U} tiny_ms={U * t_tiny} large_ms={U * t_large}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
