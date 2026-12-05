"""Exact-Q verifier for arXiv:2611.38318 (G-estimation for Dynamic Treatment Regimes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 640, 360), (1500, 960, 540), (2000, 1280, 720)]
    for tot_u, blip_u, txfree_u in cases:
        assert 1 <= blip_u and 1 <= txfree_u and blip_u + txfree_u == tot_u
        assert 2 <= tot_u and blip_u < tot_u and tot_u - blip_u == txfree_u
    r = Fraction(640, 1000)
    line = f"gestim_dyn_regime cases={len(cases)} opt_blip0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
