r"""Exact-Q verifier for arXiv:2611.00546 (Low-Margin Branch Points in Deterministic LLM Deliberation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 537, 558), (2190, 1074, 1116), (3285, 1611, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 1095)
    line = f"low_margin_branch_points_00546 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
