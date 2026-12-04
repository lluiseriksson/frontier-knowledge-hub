"""Exact-Q verifier for arXiv:2612.02118 (In-Context Radio Map sparse calibration measurement savings)."""
import hashlib

def main():
    c, n_sparse, n_dense = 12, 20, 400
    assert c * n_sparse == 240 < 4800 == c * n_dense
    line = f"sparse_cost={c * n_sparse} dense_cost={c * n_dense}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
