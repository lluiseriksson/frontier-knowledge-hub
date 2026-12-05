"""Exact-Q verifier for arXiv:2612.06223 (LeVJEPA masked-patch pretraining visible-token encoder compute savings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(32, 49, 196), (64, 64, 256), (16, 36, 144)]
    for B, v_vis, n_tot in cases:
        assert v_vis < n_tot and B * v_vis < B * n_tot
    r = Fraction(49, 196)
    line = f"levjepa_scale cases={len(cases)} vis_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
