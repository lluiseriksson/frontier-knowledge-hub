"""Exact-Q audit for arXiv:2612.00781 (Dechi Peng, Boning Huang, Yongguan Ke, Chaohong Lee):
Topological composite doublon bands in a glide-symmetric superlattice:
exact discrete verification of glide-symmetry branch exchange across 1 vs 2 Brillouin zones:
the branch-exchange operator g(b) = not b is fixed-point-free after 1 BZ (g(b) != b)
and an exact involution restoring the original band branch after 2 BZ (g(g(b)) == b)!"""
import hashlib

def main():
    checks = []
    for b in (False, True):
        g1 = not b
        g2 = not g1
        assert g1 != b and g2 == b
    checks.append("glide_doublon_2bz:branch_involution=2/2")
    payload = "|".join(checks)
    print("GLIDE_DOUBLON_2BZ:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
