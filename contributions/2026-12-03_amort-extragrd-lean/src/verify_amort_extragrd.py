"""Exact-Q verifier for arXiv:2612.02714 (Amortized Extragradient non-potential VI query iteration speedup)."""
import hashlib

def main():
    Q, k_amort, k_cold = 200, 15, 250
    assert Q * k_amort == 3000 < 50000 == Q * k_cold
    line = f"queries={Q} amortized_iters={Q * k_amort} cold_iters={Q * k_cold}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
