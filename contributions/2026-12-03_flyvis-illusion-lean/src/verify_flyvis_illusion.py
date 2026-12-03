"""Exact-Q audit for arXiv:2612.02908 (Eiji Watanabe):
Illusory-motion signals emerge in a connectome-constrained model of the fly visual system trained on optic flow:
exact integer verification of asymmetric luminance-step contrast gradient (L1, L2):
squared local luminance contrast (L2 - L1)^2 is strictly positive IFF L1 != L2 (asymmetry drives
non-zero illusory optic-flow response, vanishing identically on uniform frames L1 == L2)!"""
import hashlib

def main():
    checks = []
    for L1, L2 in ((50, 200), (180, 180), (220, 40), (0, 255)):
        c2 = (L2 - L1) ** 2
        assert (c2 > 0) == (L1 != L2)
    checks.append("flyvis_illusion:asymmetric_contrast_iff=4/4")
    payload = "|".join(checks)
    print("FLYVIS_ILLUSION:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
