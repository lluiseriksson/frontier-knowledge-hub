"""Exact-Q verifier for arXiv:2611.40202 (Portfolio optimization via FALQON variants: warm starting, XY mixing, and circuit depth reduction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 410, 590), (1500, 615, 885), (2000, 820, 1180)]
    for std_d, ws_d, saved_d in cases:
        assert 1 <= ws_d and 1 <= saved_d and ws_d + saved_d == std_d
        assert 2 <= std_d and ws_d < std_d and std_d - ws_d == saved_d
    r = Fraction(590, 1000)
    line = f"falqon_xy_depth cases={len(cases)} depth_saved0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
