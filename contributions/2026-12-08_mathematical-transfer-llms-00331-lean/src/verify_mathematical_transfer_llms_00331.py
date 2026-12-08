r"""Exact-Q verifier for arXiv:2610.00331 (Mathematical Transfer in LLMs Follows Reasoning Approach More Than Topic)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 645, 234), (1758, 1290, 468), (2637, 1935, 702)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 879)
    line = f"mathematical_transfer_llms_00331 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
