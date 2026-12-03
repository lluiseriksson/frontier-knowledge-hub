"""Exact-Q audit for arXiv:2612.02783 (Leonardo Di Nino, Lorenzo Marinucci, Gabriele D'Acunto, Sergio Barbarossa, Paolo Di Lorenzo):
Sheaf Dictionary Learning for Heterogeneous Network Signals:
exact integer verification of cellular-sheaf edge coboundary Dirichlet energy E_e = (r1*x1 - r2*x2)^2:
sheaf agreement energy is ALWAYS non-negative (E_e >= 0), vanishing (E_e == 0) IFF the restricted
node stalks agree identically across the edge (r1*x1 == r2*x2)!"""
import hashlib

def main():
    checks = []
    for r1, x1, r2, x2 in ((2, 6, 3, 4), (2, 5, 3, 4), (-1, 4, 2, -2), (5, 0, 1, 3)):
        e = (r1 * x1 - r2 * x2) ** 2
        assert e >= 0
        assert (e == 0) == (r1 * x1 == r2 * x2)
    checks.append("sheaf_dict_dir:coboundary_zero_iff=4/4")
    payload = "|".join(checks)
    print("SHEAF_DICT_DIR:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
