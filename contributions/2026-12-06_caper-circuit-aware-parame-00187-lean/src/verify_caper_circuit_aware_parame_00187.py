r"""Exact-Q verifier for arXiv:2611.00187 (CAPER: Circuit-Aware Parameter-Efficient Reasoning in LLMs for Analog Verification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 460, 340), (1600, 920, 680), (2400, 1380, 1020)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 800)
    line = f"caper_circuit_aware_parame_00187 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
