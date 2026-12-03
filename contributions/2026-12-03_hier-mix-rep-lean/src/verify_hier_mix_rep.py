"""Exact-Q audit for arXiv:2612.02688 (Luca Mondonico, Jacob Florian, Ryan Lam, Yi Cui, Zhenan Bao):
Predicting Multicomponent Mixture Properties with Hierarchical Representation Learning:
exact rational verification of permutation-invariant composition-weighted pooling
z_mix = sum_i x_i * h_i (with mole fractions x_i >= 0, sum_i x_i == 1):
strictly invariant across ALL 3! == 6 permutations of a ternary battery-electrolyte mixture
(solvent 1, solvent 2, lithium salt), AND bounded coordinate-wise within [min_i h_i, max_i h_i]!"""
from fractions import Fraction
from itertools import permutations
import hashlib

def main():
    checks = []
    # Ternary electrolyte mixture (EC, DMC, LiPF6): mole fractions summing to 1 & 2D embeddings:
    comps = [
        (Fraction(1, 2), (Fraction(3), Fraction(-1))),
        (Fraction(3, 10), (Fraction(1), Fraction(4))),
        (Fraction(1, 5), (Fraction(-2), Fraction(2))),
    ]
    assert sum(x for x, _ in comps) == Fraction(1)
    ref = tuple(sum(x * h[d] for x, h in comps) for d in range(2))
    # Verify exact invariance across ALL 6 permutations AND convex-hull bounds!
    for perm in permutations(comps):
        z = tuple(sum(x * h[d] for x, h in perm) for d in range(2))
        assert z == ref
    for d in range(2):
        vals = [h[d] for _, h in comps]
        assert min(vals) <= ref[d] <= max(vals)
    checks.append("hier_mix_rep:perm_inv_6=6/6,convex_hull_2d=2/2")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("HIER_MIX_REP:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
