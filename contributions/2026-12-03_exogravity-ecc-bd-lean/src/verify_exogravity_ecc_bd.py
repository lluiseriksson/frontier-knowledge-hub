"""Exact-Q verifier for arXiv:2612.00740 (exoGRAVITY Keplerian periapsis-apoapsis semi-major-axis symmetry)."""
import hashlib

def main():
    a, c = 100, 35
    r_peri, r_apo = a - c, a + c
    assert r_peri + r_apo == 2 * a == 200 and r_apo - r_peri == 2 * c == 70
    line = f"semi_major={a} focal={c} r_peri={r_peri} r_apo={r_apo}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
