"""Exact-Q verifier for arXiv:2612.04916 (Collective intelligence self-learning vs social-learning convex blend bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(30, 70, 100, 40, 80), (50, 50, 100, 20, 60), (20, 80, 100, 30, 90)]
    for w_self, w_soc, w_tot, q_self, q_soc in cases:
        assert w_self + w_soc == w_tot and q_self <= q_soc
        blend = w_self * q_self + w_soc * q_soc
        assert w_tot * q_self <= blend <= w_tot * q_soc
    r = Fraction(30 * 40 + 70 * 80, 100)
    line = f"coll_intel_share cases={len(cases)} blend_q={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
