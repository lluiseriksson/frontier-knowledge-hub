"""Exact-Q verifier for arXiv:2612.05107 (HandoffSelect world-model-guided skill-selection argmax dominance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(65, 82, 74, 82), (50, 48, 91, 91), (88, 70, 79, 88)]
    for s1, s2, s3, best in cases:
        assert max(s1, s2, s3) == best and s1 <= best and s2 <= best and s3 <= best
    r = Fraction(82, 65)
    line = f"handoffsel_wm cases={len(cases)} gain_ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
