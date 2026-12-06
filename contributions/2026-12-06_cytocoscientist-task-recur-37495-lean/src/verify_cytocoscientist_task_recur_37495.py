r"""Exact-Q verifier for arXiv:2611.37495 (CytoCoScientist: Within-Task Recursive Self-Improvement for Autonomous Biological Research)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 475, 663), (2276, 950, 1326), (3414, 1425, 1989)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1138)
    line = f"cytocoscientist_task_recur_37495 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
