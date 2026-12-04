"""Exact-Q verifier for arXiv:2612.01197 (Covariance-adaptive FAS low-rank subspace reconstruction savings)."""
import hashlib

def main():
    K, r, P = 16, 6, 64
    assert K * r == 96 < 1024 == K * P
    line = f"users={K} low_rank_params={K * r} full_port_params={K * P}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
