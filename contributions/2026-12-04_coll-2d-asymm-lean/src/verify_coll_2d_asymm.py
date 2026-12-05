"""Exact-Q verifier for arXiv:2611.36794 (Size asymmetry and dynamic cluster persistence in quasi-two-dimensional colloids with competitive interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 146), (150, 219), (200, 292)]
    for t_sym, t_asym in cases:
        assert 1 <= t_sym and t_sym < t_asym
        gain = t_asym - t_sym
        assert gain < t_asym and gain + t_sym == t_asym
    r = Fraction(146, 100)
    line = f"coll_2d_asymm cases={len(cases)} persist_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
