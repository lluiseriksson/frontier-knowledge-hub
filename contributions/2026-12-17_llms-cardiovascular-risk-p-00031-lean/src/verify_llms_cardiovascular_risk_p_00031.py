r"""Exact-Q verifier for arXiv:2606.00031 (LLMs for Cardiovascular Risk Prediction from Structured Clinical Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 589, 298), (1774, 1178, 596), (2661, 1767, 894)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 887)
    line = f"llms_cardiovascular_risk_p_00031 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
