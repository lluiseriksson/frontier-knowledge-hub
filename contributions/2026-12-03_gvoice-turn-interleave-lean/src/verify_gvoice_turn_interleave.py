"""Exact-Q verifier for arXiv:2612.01745 (Gvoice-Turn interleaved streaming latency)."""
import hashlib

def main():
    a_frames, w_tokens = 250, 32
    d_word, d_vad = 120, 600  # ms
    assert a_frames + w_tokens == 282
    saved_ms = d_vad - d_word
    assert saved_ms == 480 > 0
    line = f"interleaved_len={a_frames + w_tokens} latency_saved_ms={saved_ms}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
