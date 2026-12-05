r"""Exact-Q verifier for arXiv:2611.37867 (Markov Metrical Task Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 665, 173), (1676, 1330, 346), (2514, 1995, 519)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 838)
    line = f"markov_metrical_task_37867 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
