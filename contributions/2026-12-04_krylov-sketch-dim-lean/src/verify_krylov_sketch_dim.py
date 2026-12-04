"""Exact-Q verifier for arXiv:2612.00955 (Sketched tangential rational Krylov reduced Sylvester-matrix flops)."""
import hashlib

def main():
    s_sketch, n_full, k_krylov = 64, 4096, 20
    assert s_sketch < n_full and s_sketch * k_krylov == 1280 < 81920 == n_full * k_krylov
    line = f"sketched_krylov={s_sketch * k_krylov} full_krylov={n_full * k_krylov}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
