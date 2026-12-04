"""Exact-Q verifier for arXiv:2612.02921 (PIVOT articulated-object part-wise volume-density mass)."""
import hashlib

def main():
    rho1, v1, rho2, v2 = 12, 30, 8, 50
    m_tot = rho1 * v1 + rho2 * v2
    assert m_tot == 760
    line = f"m1={rho1*v1} m2={rho2*v2} m_tot={m_tot}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
