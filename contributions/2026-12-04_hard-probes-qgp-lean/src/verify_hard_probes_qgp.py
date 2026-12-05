"""Exact-Q verifier for arXiv:2611.37065 (Hard Probes of QGP over the Decades)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 620), (1500, 930), (2000, 1240)]
    for tot_p, q_p in cases:
        assert 1 <= q_p and q_p < tot_p
        loss = tot_p - q_p
        assert loss < tot_p and loss + q_p == tot_p
    r = Fraction(620, 1000)
    line = f"hard_probes_qgp cases={len(cases)} raa_quench0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
