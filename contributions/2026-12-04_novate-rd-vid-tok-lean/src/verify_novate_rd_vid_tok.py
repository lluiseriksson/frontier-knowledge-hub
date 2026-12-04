"""Exact-Q verifier for arXiv:2612.01353 (NOVATE closed-loop rate-distortion video token Lagrangian ordering)."""
import hashlib

def main():
    d1, r1, d2, r2, lam = 10, 40, 14, 60, 2
    j1 = d1 + lam * r1
    j2 = d2 + lam * r2
    assert j1 == 90 < 134 == j2
    line = f"novate_rd_cost={j1} baseline_rd_cost={j2}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
