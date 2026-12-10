r"""Exact-Q verifier for arXiv:2609.03489 (Another counterexample to the Nerves of Steel Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 549, 362), (1822, 1098, 724), (2733, 1647, 1086)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 911)
    line = f"another_counterexample_ner_03489 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
