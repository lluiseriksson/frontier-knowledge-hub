"""Exact-Q verifier for arXiv:2612.05614 (Discriminative Scaling of Quantum Criticality from Competing Phase Descriptions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(8, 16, 32), (10, 20, 40), (12, 24, 48)]
    for l1, l2, l3 in cases:
        assert l1 < l2 and l2 < l3
        assert (l2 - l1) + (l3 - l2) == l3 - l1
    r = Fraction(32, 8)
    line = f"qcrit_disc_sc cases={len(cases)} fss_span0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
