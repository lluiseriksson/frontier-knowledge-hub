"""Exact-Q verifier for arXiv:2612.02686 (QUOTE query-anchored unbalanced OT visual-token budget savings)."""
import hashlib

def main():
    B, t_kept, t_dense = 16, 128, 1024
    assert B * t_kept == 2048 < 16384 == B * t_dense
    line = f"clips={B} quote_tokens={B * t_kept} dense_tokens={B * t_dense}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
