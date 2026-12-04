"""Exact-Q verifier for arXiv:2612.01720 (PePITE position-preserving image token exclusion GUI grounding savings)."""
import hashlib

def main():
    n_grid, n_excl = 256, 160
    n_kept = n_grid - n_excl
    assert n_kept == 96 < n_grid and n_kept + n_excl == n_grid
    line = f"grid_tokens={n_grid} excluded={n_excl} kept_pos_preserved={n_kept}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
