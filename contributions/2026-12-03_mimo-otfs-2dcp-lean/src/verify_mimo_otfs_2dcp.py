"""Exact-Q verifier for arXiv:2612.02153 (MIMO-OTFS 2D cyclic-prefix delay-Doppler resource grid expansion)."""
import hashlib

def main():
    M, N, cpd, cpt = 32, 16, 4, 2
    grid_cp = (M + cpd) * (N + cpt)
    grid_raw = M * N
    assert grid_cp == 648 >= 512 == grid_raw
    line = f"raw_grid={grid_raw} cp_2d_grid={grid_cp} guard_overhead={grid_cp - grid_raw}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
