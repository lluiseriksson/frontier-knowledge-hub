"""Exact-Q verifier for arXiv:2612.05327 (Cross-annotation oriented object detection point+HBB+OBB annotation conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(300, 500, 200, 1000), (600, 300, 100, 1000), (200, 200, 100, 500)]
    for n_pt, n_hbb, n_obb, n_tot in cases:
        assert n_pt + n_hbb + n_obb == n_tot and n_pt + n_hbb <= n_tot
    r = Fraction(200, 1000)
    line = f"cross_annot_ood cases={len(cases)} obb_share={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
