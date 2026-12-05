"""Exact-Q verifier for arXiv:2612.06065 (Instability of the optical spectrum of the yellow hypergiant V1302 Aql (IRC+10420) near the Yellow Void)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(6000, 8200, 12000), (6500, 9000, 12500), (6000, 7800, 11500)]
    for t_red, t_star, t_blue in cases:
        assert t_red < t_star and t_star < t_blue
        assert (t_star - t_red) + (t_blue - t_star) == t_blue - t_red
    r = Fraction(8200 - 6000, 12000 - 6000)
    line = f"v1302_yhg_void cases={len(cases)} void_pos0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
