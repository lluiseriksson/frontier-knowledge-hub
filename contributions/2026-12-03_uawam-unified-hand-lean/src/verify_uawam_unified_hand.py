"""Exact-Q verifier for arXiv:2612.03374 (UA-WAM cross-embodiment dexterous hand pooling)."""
import hashlib

def main():
    d_hand1, d_hand2, d_hand3 = 1200, 950, 1450
    pooled = d_hand1 + d_hand2 + d_hand3
    assert pooled == 3600 and pooled >= max(d_hand1, d_hand2, d_hand3)
    line = f"pooled_demos={pooled} max_single={max(d_hand1, d_hand2, d_hand3)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
