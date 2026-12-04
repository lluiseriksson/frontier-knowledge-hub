"""Exact-Q verifier for arXiv:2612.02874 (MLP Cache post-hoc Transformer inference compute savings)."""
import hashlib

def main():
    n_hit, n_miss, c_cache, c_mlp = 60, 40, 2, 16
    cached_cost = n_hit * c_cache + n_miss * c_mlp
    full_cost = (n_hit + n_miss) * c_mlp
    assert cached_cost == 760 < 1600 == full_cost
    line = f"cached={cached_cost} full_mlp={full_cost} saved={full_cost - cached_cost}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
