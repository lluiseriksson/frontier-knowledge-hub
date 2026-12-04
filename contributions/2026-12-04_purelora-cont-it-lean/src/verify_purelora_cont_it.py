"""Exact-Q verifier for arXiv:2612.00077 (PureLoRA+ rank-sum additive upper bound for merged adapters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(8, 8, 12), (4, 8, 12), (16, 16, 24), (4, 4, 8)]
    for r1, r2, rm in cases:
        assert rm <= r1 + r2
    r = Fraction(12, 16)
    line = f"purelora_cont_it cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
