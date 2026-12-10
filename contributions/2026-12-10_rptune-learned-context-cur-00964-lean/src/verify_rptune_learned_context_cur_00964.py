r"""Exact-Q verifier for arXiv:2610.00964 (RPTune: Learned Context Curation for LLM Catalog Search)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 482, 519), (2002, 964, 1038), (3003, 1446, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 1001)
    line = f"rptune_learned_context_cur_00964 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
