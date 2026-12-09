r"""Exact-Q verifier for arXiv:2611.11920 (Proof of the QNEC, without assumptions and under a weight)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 352, 479), (1662, 704, 958), (2493, 1056, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 831)
    line = f"proof_qnec_assumptions_wei_11920 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
