"""Exact-Q verifier for arXiv:2612.00102 (SU(5) x SU(3)_H fake GUT adjoint gauge-boson dimension 24 + 8 = 32)."""
import hashlib

def main():
    N, M = 5, 3
    dim_suN = N * N - 1
    dim_suM = M * M - 1
    tot = dim_suN + dim_suM
    assert dim_suN == 24 and dim_suM == 8 and tot == 32
    line = f"dim_SU5={dim_suN} dim_SU3H={dim_suM} total_gauge_bosons={tot}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
