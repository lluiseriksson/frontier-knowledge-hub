"""Exact-Q verifier for arXiv:2612.04430 (Strongly regular graph fundamental parameter identity k(k-lam-1)=mu(n-k-1))."""
import hashlib
from fractions import Fraction

def main():
    # Classic SRGs: C5=(5,2,0,1), Petersen=(10,3,0,1), Paley9=(9,4,1,2), Shrikhande=(16,6,2,2)
    srgs = [(5, 2, 0, 1), (10, 3, 0, 1), (9, 4, 1, 2), (16, 6, 2, 2)]
    for n, k, lam, mu in srgs:
        assert k * (k - lam - 1) == mu * (n - k - 1)
    r = Fraction(10, 3)
    line = f"srg_dir_iso cases={len(srgs)} petersen={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
