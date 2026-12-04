"""Exact-Q verifier for arXiv:2612.01695 (TrajRoformer sparse trajectory recovery interpolated-point count)."""
import hashlib

def main():
    n_obs, k_sub = 12, 4
    n_dense = (n_obs - 1) * k_sub + 1
    assert n_dense == 45 and n_obs < n_dense
    line = f"sparse_obs={n_obs} interp_factor={k_sub} dense_points={n_dense}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
