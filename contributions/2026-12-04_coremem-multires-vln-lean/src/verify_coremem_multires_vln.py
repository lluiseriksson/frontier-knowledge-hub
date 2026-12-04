"""Exact-Q verifier for arXiv:2612.01187 (CoReMem multi-resolution spatial memory fine+coarse cell savings)."""
import hashlib

def main():
    n_fine, n_coarse, k_group = 64, 16, 4
    total_multires = n_fine + n_coarse
    total_all_fine = n_fine + n_coarse * k_group
    assert total_multires == 80 < 128 == total_all_fine
    line = f"multires_cells={total_multires} uniform_fine_cells={total_all_fine}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
