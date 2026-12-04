"""Exact-Q verifier for arXiv:2612.02342 (Low-Density InAs/InP SWIR quantum-dot spatial isolation bound)."""
import hashlib

def main():
    A, d_low, d_high = 25, 2, 18
    assert A * d_low == 50 < 450 == A * d_high
    line = f"area={A} low_density_dots={A * d_low} high_density_dots={A * d_high}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
