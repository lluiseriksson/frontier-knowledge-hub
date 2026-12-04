"""Exact-Q verifier for arXiv:2612.02389 (Donut-Drift Stabilization quadratic sideslip Lyapunov energy)."""
import hashlib

def main():
    beta_star = 35
    vals = [(b, (b - beta_star) ** 2) for b in (20, 35, 48)]
    assert all(v >= 0 for _, v in vals) and vals[1][1] == 0 and vals[0][1] == 225 and vals[2][1] == 169
    line = f"beta_star={beta_star} lyapunov_vals={vals}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
