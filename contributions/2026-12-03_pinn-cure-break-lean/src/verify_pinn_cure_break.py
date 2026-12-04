"""Exact-Q verifier for arXiv:2612.03173 (PINN/PINO aerospace cure-cycle break-even reuse inequality)."""
import hashlib

def main():
    c_train, c_rev, c_inf, c_fem, K = 4000, 1000, 2, 500, 12
    surrogate_total = c_train + c_rev + K * c_inf
    fem_total = K * c_fem
    assert surrogate_total == 5024 <= 6000 == fem_total
    line = f"K={K} surrogate={surrogate_total} fem={fem_total} net_saved={fem_total - surrogate_total}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
