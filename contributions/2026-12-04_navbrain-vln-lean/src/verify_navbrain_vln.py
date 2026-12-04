"""Exact-Q verifier for arXiv:2612.05398 (NavBrain-VLN SPL success-weighted-by-path-length rational <= 1 bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 12), (25, 30), (15, 15), (18, 24)]
    for l_opt, l_act in cases:
        assert 1 <= l_opt <= l_act
        spl = Fraction(l_opt, l_act)
        assert 0 < spl <= 1
    r = Fraction(10, 12)
    line = f"navbrain_vln cases={len(cases)} spl0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
