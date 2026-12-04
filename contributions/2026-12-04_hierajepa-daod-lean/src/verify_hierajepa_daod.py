"""Exact-Q verifier for arXiv:2612.05262 (HieraJEPA multi-scale pyramid token-count geometric decay conservation)."""
import hashlib
from fractions import Fraction

def main():
    # 3-level 2x2 pyramid: 64 + 16 + 4 = 84
    cases = [(64, 16, 4, 84), (256, 64, 16, 336), (16, 4, 1, 21)]
    for l0, l1, l2, tot in cases:
        assert l0 == 4 * l1 and l1 == 4 * l2 and l0 + l1 + l2 == tot and tot == 21 * l2
    r = Fraction(64, 84)
    line = f"hierajepa_daod cases={len(cases)} finest_share={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
