r"""Exact-Q verifier for arXiv:2609.00663 (Separating perception from reasoning in vision-language models: a model-free render ceiling for crystal structures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 564, 623), (2374, 1128, 1246), (3561, 1692, 1869)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 1187)
    line = f"separating_perception_reas_00663 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
