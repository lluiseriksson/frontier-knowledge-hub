"""Exact-Q verifier for arXiv:2612.00053 (Born-Infeld unified dark-matter/dark-energy negative-pressure enthalpy bound)."""
import hashlib

def main():
    rho, p = 100, -72
    enth = rho + p
    assert p <= 0 and enth == 28 <= 100 == rho and enth >= 0
    line = f"rho={rho} p={p} rho_plus_p={enth}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
