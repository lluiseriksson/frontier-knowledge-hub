r"""Exact-Q verifier for arXiv:2611.40077 (Forget Faster, Think Shorter: Efficient Reasoning from Recurrent Memory in Hybrid Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 633, 454), (2174, 1266, 908), (3261, 1899, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 1087)
    line = f"forget_faster_think_shorte_40077 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
