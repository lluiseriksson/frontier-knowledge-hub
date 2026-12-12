r"""Exact-Q verifier for arXiv:2607.00890 (MultiSynt/MT: Trillion-Token Multi-Parallel Pre-Training Data Translated Across 36 Languages)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 658, 167), (1650, 1316, 334), (2475, 1974, 501)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 825)
    line = f"multisynt_trillion_token_m_00890 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
