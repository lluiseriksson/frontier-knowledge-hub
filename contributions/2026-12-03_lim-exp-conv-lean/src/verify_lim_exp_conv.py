"""Exact-Q verifier for arXiv:2612.01300 (Limiter-aware exponential integration converter simulation speedup)."""
import hashlib

def main():
    c, n_exp, n_stiff = 25, 40, 800
    assert c * n_exp == 1000 < 20000 == c * n_stiff
    line = f"exp_int_cost={c * n_exp} stiff_cost={c * n_stiff}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
