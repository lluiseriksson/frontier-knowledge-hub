"""Exact-Q verifier for arXiv:2612.02647 (N=2 superconformal Sp(N) beta-function cancellation)."""
import hashlib

def main():
    for N in [1, 2, 5, 10, 50]:
        # Sp(N) dual Coxeter = N + 1; 1 antisymmetric (index N-1) + 4 fundamentals (index 4*1/2 = 2) => N + 1
        b0 = 2 * (N + 1) - 2 * ((N - 1) + 2)
        assert b0 == 0
    line = "spn_n2_conformal_beta0_exact=0"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
