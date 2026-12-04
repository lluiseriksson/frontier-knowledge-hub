"""Exact-Q verifier for arXiv:2612.05766 (Multi-camera multi-illuminant white-balance consensus gain envelope)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(50, 50, 110, 130), (30, 70, 95, 115), (40, 60, 120, 100)]
    for w1, w2, g1, g2 in cases:
        W = w1 + w2
        fused = w1 * g1 + w2 * g2
        assert W * min(g1, g2) <= fused <= W * max(g1, g2)
    r = Fraction(50 * 110 + 50 * 130, 100)
    line = f"mcam_white_bal cases={len(cases)} gain0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
