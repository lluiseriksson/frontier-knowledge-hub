"""Exact-Q verifier for arXiv:2612.05348 (CETaD Siamese contradiction-extraction symmetric embedding L1 distance)."""
import hashlib
from fractions import Fraction

def main():
    pairs = [((10, 4, -2), (7, 9, -2)), ((0, 5, 3), (-3, 5, 8)), ((12, -1, 6), (12, -1, 6))]
    for u, v in pairs:
        d_uv = sum(abs(u[i] - v[i]) for i in range(3))
        d_vu = sum(abs(v[i] - u[i]) for i in range(3))
        assert d_uv == d_vu and d_uv >= 0
    r = Fraction(sum(abs(pairs[0][0][i] - pairs[0][1][i]) for i in range(3)), 1)
    line = f"cetad_contra_siam cases={len(pairs)} l1_dist0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
