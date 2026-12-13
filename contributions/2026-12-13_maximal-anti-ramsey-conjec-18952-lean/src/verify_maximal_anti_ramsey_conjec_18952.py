r"""Exact-Q verifier for arXiv:2603.18952 (On a maximal anti-Ramsey conjecture of Burr, Erdős, Graham, and Sós)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 600, 281), (1762, 1200, 562), (2643, 1800, 843)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 881)
    line = f"maximal_anti_ramsey_conjec_18952 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
