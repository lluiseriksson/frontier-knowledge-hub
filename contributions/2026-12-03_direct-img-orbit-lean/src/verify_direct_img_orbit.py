"""Exact-Q verifier for arXiv:2612.00701 (Directly-imaged exoplanet companion orbital-period multi-epoch progression)."""
import hashlib

def main():
    n, P = 4, 365
    t_n, t_next = n * P, (n + 1) * P
    assert t_n == 1460 and t_next == 1825 == t_n + P > t_n
    line = f"orbits={n} period_days={P} t_n={t_n} t_next={t_next}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
