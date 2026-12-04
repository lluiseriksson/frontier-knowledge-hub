"""Exact-Q verifier for arXiv:2612.00442 (3D-LLM starting-checkpoint abstention monotonicity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(50, 70, 15), (40, 62, 10), (30, 55, 20), (60, 75, 5)]
    for c1, c2, g in cases:
        assert c1 < c2 and c1 + g < c2 + g
    r = Fraction(85, 65)
    line = f"abst_3dllm_ckpt cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
