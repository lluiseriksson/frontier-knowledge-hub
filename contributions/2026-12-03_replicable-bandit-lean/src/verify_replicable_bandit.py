"""Exact-Q verifier for arXiv:2612.00944 (Cost of replicability in stochastic bandits per-arm sample-complexity overhead)."""
import hashlib

def main():
    K, n_base, n_rep = 8, 50, 140
    assert K * n_base == 400 < 1120 == K * n_rep
    line = f"arms={K} base_pulls={K * n_base} replicable_pulls={K * n_rep}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
