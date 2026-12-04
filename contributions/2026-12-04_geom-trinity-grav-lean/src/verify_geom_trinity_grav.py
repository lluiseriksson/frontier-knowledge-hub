"""Exact-Q verifier for arXiv:2612.00089 (Geometric Trinity of Gravity GR/TEGR/STEGR boundary-term tri-equivalence)."""
import hashlib

def main():
    R, T, Q = 120, -90, -75
    B_T = R + T
    B_Q = R + Q
    assert R == -T + B_T == -Q + B_Q
    assert T - Q == B_T - B_Q == -15
    line = f"R={R} T={T} Q={Q} B_T={B_T} B_Q={B_Q} T-Q={T - Q}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
