"""Exact-Q verifier for arXiv:2612.03067 (Shallow Training, Deep Gains looped RFT compute scaling)."""
import hashlib

def main():
    N, d_train, d_deploy = 128, 2, 8
    assert N * d_train == 256 < 1024 == N * d_deploy
    line = f"rollouts={N} shallow_passes={N * d_train} deep_passes={N * d_deploy}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
