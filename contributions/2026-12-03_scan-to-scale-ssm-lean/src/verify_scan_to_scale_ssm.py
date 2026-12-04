"""Exact-Q verifier for arXiv:2612.03931 (Hierarchical 2D vision multi-scale 2x2 pooling token reduction)."""
import hashlib

def main():
    h, w = 28, 28
    fine = (2 * h) * (2 * w)
    coarse = h * w
    assert fine == 4 * coarse == 3136 and fine - coarse == 3 * coarse == 2352
    line = f"fine={fine} coarse={coarse} reduced={fine - coarse}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
