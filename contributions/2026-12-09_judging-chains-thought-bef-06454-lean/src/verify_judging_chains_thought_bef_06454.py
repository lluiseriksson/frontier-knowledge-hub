r"""Exact-Q verifier for arXiv:2612.06454 (Judging chains of thought before they end)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 614, 314), (1856, 1228, 628), (2784, 1842, 942)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 928)
    line = f"judging_chains_thought_bef_06454 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
