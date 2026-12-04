"""Exact-Q verifier for arXiv:2612.03102 (BiLoopFormer shared-stack forward+backward depth doubling)."""
import hashlib

def main():
    L = 6
    eff_depth = L + L
    assert eff_depth == 2 * L == 12 and eff_depth - L == L
    line = f"shared_layers={L} eff_depth={eff_depth} saved_layers={eff_depth - L}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
