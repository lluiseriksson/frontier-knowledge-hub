"""Exact-Q verifier for arXiv:2612.01145 (Refusal direction steering orthogonal projection)."""
import hashlib
from fractions import Fraction

def main():
    h = (Fraction(7, 1), Fraction(4, 1))
    r = (Fraction(3, 1), Fraction(4, 1))
    dot_hr = h[0]*r[0] + h[1]*r[1]
    nr2 = r[0]*r[0] + r[1]*r[1]
    h_proj = (h[0] - dot_hr * r[0] / nr2, h[1] - dot_hr * r[1] / nr2)
    # Exact orthogonality h_proj . r == 0
    assert h_proj[0]*r[0] + h_proj[1]*r[1] == 0
    # Norm contraction ||h_proj||^2 <= ||h||^2
    nh2 = h[0]**2 + h[1]**2
    nhp2 = h_proj[0]**2 + h_proj[1]**2
    assert nhp2 < nh2
    line = f"dot_hr={dot_hr} nr2={nr2} orth=0 nh2={nh2} nhp2={nhp2}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
