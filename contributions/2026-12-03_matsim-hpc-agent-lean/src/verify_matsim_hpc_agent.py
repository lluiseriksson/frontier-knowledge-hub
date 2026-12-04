"""Exact-Q verifier for arXiv:2612.03341 (MATSIM-AGENTS MLIP pre-screening DFT HPC-cost savings)."""
import hashlib

def main():
    n_cand, n_dft, c_dft = 500, 35, 120
    assert n_dft <= n_cand
    saved = (n_cand - n_dft) * c_dft
    assert n_cand * c_dft - n_dft * c_dft == saved == 55800
    line = f"candidates={n_cand} dft_runs={n_dft} saved_dft_hrs={saved}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
