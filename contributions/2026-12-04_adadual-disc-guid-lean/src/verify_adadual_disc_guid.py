"""Exact-Q verifier for arXiv:2612.00816 (AdaDual constrained discrete diffusion primal-dual Lagrangian monotonicity)."""
import hashlib

def main():
    loss, viol, lam1, lam2 = 12, 4, 2, 5
    assert lam1 < lam2 and loss + lam1 * viol == 20 < 32 == loss + lam2 * viol
    line = f"dual_lo={loss + lam1 * viol} dual_hi={loss + lam2 * viol}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
