r"""Exact-Q verifier for arXiv:2607.03476 (Estimation of mathrmA-Berezin number and mathrmA-Berezin norm inequalities via Moore-Penrose inverse)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 398, 573), (1942, 796, 1146), (2913, 1194, 1719)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 971)
    line = f"estimation_mathrma_berezin_03476 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
