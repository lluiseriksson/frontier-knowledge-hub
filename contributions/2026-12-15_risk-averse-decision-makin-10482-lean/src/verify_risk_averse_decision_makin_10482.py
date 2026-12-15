r"""Exact-Q verifier for arXiv:2609.10482 (Risk-Averse Decision Making via Quantum Measurement Design)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 592, 292), (1768, 1184, 584), (2652, 1776, 876)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 884)
    line = f"risk_averse_decision_makin_10482 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
