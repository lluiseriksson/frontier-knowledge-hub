"""Exact-Q verifier for arXiv:2612.05862 (In-space satellite servicing shared human-autonomy convex blending bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(30, 100, 40, 80), (60, 100, 90, 50), (50, 100, 70, 70)]
    for alpha, A, u_h, u_a in cases:
        u_cmd = alpha * u_h + (A - alpha) * u_a
        assert A * min(u_h, u_a) <= u_cmd <= A * max(u_h, u_a)
    r = Fraction(30 * 40 + 70 * 80, 100)
    line = f"sat_serv_shctrl cases={len(cases)} cmd0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
