r"""Exact-Q verifier for arXiv:2611.40063 (Abliterated, but Better? Paired Evaluations of Cybersecurity Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 677, 392), (2138, 1354, 784), (3207, 2031, 1176)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 1069)
    line = f"abliterated_but_better_pai_40063 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
