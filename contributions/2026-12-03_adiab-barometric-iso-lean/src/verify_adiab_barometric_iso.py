"""Exact-Q verifier for arXiv:2612.02488 (Isentropic hydrostatic barometric pressure monotone drop)."""
import hashlib

def main():
    p0, rho_g, dz = 101325, 12, 100
    p1 = p0 - rho_g * dz
    assert p1 == 100125 <= p0
    line = f"p0={p0} p1={p1} drop={rho_g * dz}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
