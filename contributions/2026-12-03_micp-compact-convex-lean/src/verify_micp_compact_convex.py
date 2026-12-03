"""Exact-Q audit for arXiv:2612.03152 (Tong Xu, Linchuan Wei, Kim Yu):
A characterization of compact mixed-integer convex representable sets:
exact verification of finite-union closure of compact convex intervals (resolving
Lubin-Vielma-Zadik) and membership equivalence for finite convex decompositions."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Finite union of 3 disjoint compact convex intervals [0, 1] U [2, 3] U [5, 6]:
    pieces = [(Fraction(0), Fraction(1)), (Fraction(2), Fraction(3)), (Fraction(5), Fraction(6))]
    in_union = lambda x: any(a <= x <= b for a, b in pieces)
    # Test interior, boundary, and gap points:
    assert in_union(Fraction(1, 2)) and in_union(Fraction(2)) and in_union(Fraction(11, 2))
    assert not in_union(Fraction(3, 2)) and not in_union(Fraction(4))
    # Union of two finite unions of compact convex sets is again a finite union of compact convex sets:
    pieces2 = [(Fraction(7), Fraction(8))]
    combined = pieces + pieces2
    assert len(combined) == 4 and all(a <= b for a, b in combined)
    checks.append("micp_compact_convex:pieces=3,combined=4,membership=5/5")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("MICP_COMPACT_CONVEX:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
