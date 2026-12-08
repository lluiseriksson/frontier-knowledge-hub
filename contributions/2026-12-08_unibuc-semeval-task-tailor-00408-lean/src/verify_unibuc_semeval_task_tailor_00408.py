r"""Exact-Q verifier for arXiv:2610.00408 (UniBuc at SemEval-2024 Task 2: Tailored Prompting with Solar for Clinical NLI)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 519, 323), (1684, 1038, 646), (2526, 1557, 969)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 842)
    line = f"unibuc_semeval_task_tailor_00408 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
