"""Exact-Q verifier for arXiv:2612.00054 (Generalized orthogonal Procrustes 2D reflection & quarter-turn norm invariance)."""
import hashlib

def main():
    x, y = -9, 14
    n0 = x * x + y * y
    n_rot = (-y) * (-y) + x * x
    n_ref = (-x) * (-x) + y * y
    assert n0 == n_rot == n_ref == 277
    line = f"norm2={n0} rot90_norm2={n_rot} refl_norm2={n_ref}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
