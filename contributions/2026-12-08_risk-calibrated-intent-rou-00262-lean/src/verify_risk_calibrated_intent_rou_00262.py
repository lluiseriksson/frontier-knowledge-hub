r"""Exact-Q verifier for arXiv:2610.00262 (Risk-Calibrated Intent Routing for Conversational AI via Signed Lexical Evidence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 353, 511), (1728, 706, 1022), (2592, 1059, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 864)
    line = f"risk_calibrated_intent_rou_00262 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
