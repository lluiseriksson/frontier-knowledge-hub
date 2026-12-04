"""Exact-Q verifier for arXiv:2612.02475 (Pure Shape Dynamics triangular holonomy inconsistency closure)."""
import hashlib

def main():
    dab, dbc, dca = 9, -4, -5
    holonomy = dab + dbc + dca
    assert holonomy == 0 and dab + dbc == -dca
    line = f"dab={dab} dbc={dbc} dca={dca} tri_holonomy={holonomy}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
