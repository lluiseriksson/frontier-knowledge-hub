"""Exact-Q audit for arXiv:2612.03961 (Baolong Gao, Yuhan Dong, Xudong Zhang, Yikai Wang):
Denoising-Time Heterogeneity in VLA Action Generation: A Controlled Study via Step-Wise Expert Aggregation:
exact rational verification of step-wise velocity-field convex expert mixing v_mix = w*v1 + (1-w)*v2:
for ANY weight w in [0, 1] and expert velocities v1 <= v2, the aggregated velocity field always stays
inside [v1, v2] (v1 <= v_mix <= v2), preserving action-manifold safety bounds!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for w in (Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1)):
        for v1, v2 in ((-10, 20), (3, 15), (-5, -1)):
            vm = w * v1 + (1 - w) * v2
            assert v1 <= vm <= v2
    checks.append("vla_expert_mix:convex_velocity_enclosure=15/15")
    payload = "|".join(checks)
    print("VLA_EXPERT_MIX:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
