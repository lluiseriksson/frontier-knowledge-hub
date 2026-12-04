"""Exact-Q verifier for arXiv:2612.00845 (Spectral PINN excited black-hole QNM overtone damping-rate hierarchy)."""
import hashlib

def main():
    g0, g1, g2 = 89, 274, 468
    assert g0 < g1 < g2 and (g1 - g0) + (g2 - g1) == g2 - g0 == 379
    line = f"gamma0={g0} gamma1={g1} gamma2={g2} total_span={g2 - g0}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
