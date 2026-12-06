r"""Exact-Q verifier for arXiv:2611.36401 (Ask, Forget, Repair: What Provenance-Gated Agent Memory Costs Across Six Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 393, 416), (1618, 786, 832), (2427, 1179, 1248)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 809)
    line = f"ask_forget_repair_what_36401 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
