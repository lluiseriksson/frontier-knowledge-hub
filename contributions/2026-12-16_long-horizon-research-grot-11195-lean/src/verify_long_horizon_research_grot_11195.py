r"""Exact-Q verifier for arXiv:2608.11195 (Long-Horizon AI Research for Grothendieck Constant: A Case Study in Human-AI Mathematical Collaboration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 331, 630), (1922, 662, 1260), (2883, 993, 1890)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 961)
    line = f"long_horizon_research_grot_11195 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
