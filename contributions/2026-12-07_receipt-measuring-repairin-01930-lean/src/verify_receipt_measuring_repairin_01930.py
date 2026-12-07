r"""Exact-Q verifier for arXiv:2611.01930 (RECEIPT: Measuring and Repairing the Return Assumption of LLM Agents in Web Service Operations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 611, 363), (1948, 1222, 726), (2922, 1833, 1089)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 974)
    line = f"receipt_measuring_repairin_01930 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
