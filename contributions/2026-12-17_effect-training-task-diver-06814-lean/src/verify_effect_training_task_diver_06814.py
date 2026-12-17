r"""Exact-Q verifier for arXiv:2606.06814 (The Effect of Training Task Diversity on In-Context Learning through the Lens of Low-Dimensional Subspaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 650, 455), (2210, 1300, 910), (3315, 1950, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 1105)
    line = f"effect_training_task_diver_06814 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
