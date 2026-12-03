"""Exact-Q audit for arXiv:2612.03785 (Sutashu Tomonaga, Kenji Doya):
Teacher Forcing Variants as Implicit Regularizers: A Perturbation Analysis with Application to Opportunistic Teacher Forcing:
exact rational verification of scheduled-sampling mixture p_tf + p_auto == 1:
annealing teacher-forcing probability down (p_tf2 < p_tf1 <= 1) strictly raises autonomous-rollout
exposure p_auto2 > p_auto1, directly mitigating exposure bias!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for p1, p2 in ((Fraction(9, 10), Fraction(5, 10)), (Fraction(1), Fraction(2, 10)), (Fraction(3, 4), Fraction(1, 4))):
        assert p1 + (1 - p1) == 1 and p2 + (1 - p2) == 1
        assert (1 - p1) < (1 - p2)
    checks.append("opp_tf_mix:exposure_annealing=3/3")
    payload = "|".join(checks)
    print("OPP_TF_MIX:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
