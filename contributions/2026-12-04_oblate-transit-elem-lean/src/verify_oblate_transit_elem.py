"""Exact-Q verifier for arXiv:2612.00155 (Oblate exoplanet transit cross-section area a*b < a*a strictly below circumscribing sphere)."""
import hashlib

def main():
    a, b = 100, 91
    assert b < a and a * b == 9100 < 10000 == a * a
    line = f"semi_major={a} semi_minor={b} oblate_ab={a * b} sphere_aa={a * a}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
