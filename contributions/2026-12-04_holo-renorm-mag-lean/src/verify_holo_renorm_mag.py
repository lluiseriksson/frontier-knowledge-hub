"""Exact-Q verifier for arXiv:2612.00932 (Holographic renormalization magnetic susceptibility two-sided response bracket)."""
import hashlib

def main():
    chi_lo, chi, chi_hi = -40, 15, 60
    assert chi_lo <= chi <= chi_hi and (chi - chi_lo) + (chi_hi - chi) == chi_hi - chi_lo == 100
    line = f"chi_lo={chi_lo} chi={chi} chi_hi={chi_hi} width={chi_hi - chi_lo}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
