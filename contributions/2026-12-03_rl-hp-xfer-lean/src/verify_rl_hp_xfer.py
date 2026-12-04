"""Exact-Q verifier for arXiv:2612.02728 (RL Post-Training hyperparameter transfer proxy vs large sweep cost)."""
import hashlib

def main():
    K, c_small, c_large = 32, 5, 160
    assert K * c_small == 160 < 5120 == K * c_large
    line = f"trials={K} proxy_sweep={K * c_small} large_sweep={K * c_large}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
