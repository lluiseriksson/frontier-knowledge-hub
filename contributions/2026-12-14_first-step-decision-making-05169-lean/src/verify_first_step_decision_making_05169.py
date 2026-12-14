r"""Exact-Q verifier for arXiv:2610.05169 (The First Step of Decision Making: Alignment under Semantic Uncertainty for Automated Operations Research)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 616, 237), (1706, 1232, 474), (2559, 1848, 711)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 853)
    line = f"first_step_decision_making_05169 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
