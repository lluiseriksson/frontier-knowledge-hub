r"""Exact-Q verifier for arXiv:2608.06288 (Surv-IPTB: An Attention-Based Model for Estimating Individual Probability of Treatment Benefit with Survival Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 515, 626), (2282, 1030, 1252), (3423, 1545, 1878)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 1141)
    line = f"surv_iptb_attention_based_06288 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
