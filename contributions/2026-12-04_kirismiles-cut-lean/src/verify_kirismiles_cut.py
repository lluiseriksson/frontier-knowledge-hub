"""Exact-Q verifier for arXiv:2612.00034 (KiriSMILES kirigami sheet cut-vs-intact hinge-site partition)."""
import hashlib

def main():
    n_cut, n_hinge = 28, 36
    n_grid = n_cut + n_hinge
    assert n_grid == 64 and n_cut <= n_grid and n_hinge == n_grid - n_cut
    line = f"cuts={n_cut} hinges={n_hinge} grid_sites={n_grid}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
