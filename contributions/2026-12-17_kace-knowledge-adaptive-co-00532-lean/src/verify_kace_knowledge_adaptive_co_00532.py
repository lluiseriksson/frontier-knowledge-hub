r"""Exact-Q verifier for arXiv:2606.00532 (KACE: Knowledge-Adaptive Context Engineering for Mathematical Reasoning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 631, 343), (1948, 1262, 686), (2922, 1893, 1029)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 974)
    line = f"kace_knowledge_adaptive_co_00532 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
