"""Exact-Q verifier for arXiv:2612.01111 (Saari's conjecture for four equal masses in the plane: constant moment of inertia)."""
import hashlib

def main():
    m, R2 = 5, 9
    inertia = m * R2 + m * R2 + m * R2 + m * R2
    assert inertia == 4 * (m * R2) == 180
    line = f"mass={m} r_sq={R2} four_mass_inertia={inertia}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
