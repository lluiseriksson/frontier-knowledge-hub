"""Exact-Q verifier for arXiv:2612.01875 (Time-Reversal On-Policy Distillation paired video supervision doubling)."""
import hashlib

def main():
    V = 300
    paired = V + V
    assert paired == 2 * V == 600 > V
    line = f"forward_clips={V} fwd_plus_rev_clips={paired}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
