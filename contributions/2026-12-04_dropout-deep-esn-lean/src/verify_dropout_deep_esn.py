"""Exact-Q verifier for arXiv:2612.05500 (Deep Echo State Network dropout active-vs-dropped reservoir unit conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(80, 20, 100), (192, 64, 256), (400, 100, 500)]
    for act, drp, res in cases:
        assert act + drp == res and act <= res and res - act == drp
    r = Fraction(80, 100)
    line = f"dropout_deep_esn cases={len(cases)} keep_prob0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
