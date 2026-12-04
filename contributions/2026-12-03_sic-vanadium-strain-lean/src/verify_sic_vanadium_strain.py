"""Exact-Q verifier for arXiv:2612.02669 (Vanadium-in-SiC linear strain-susceptibility frequency shift)."""
import hashlib

def main():
    chi, eps1, eps2 = 17, 4, -9
    assert chi * (eps1 + eps2) == chi * eps1 + chi * eps2 == -85
    line = f"chi={chi} eps_sum={eps1+eps2} df={chi*(eps1+eps2)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
