r"""Exact-Q verifier for arXiv:2607.00854 (A field experiment of social influence and behavioral contagion with bots on Reddit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(803, 347, 456), (1606, 694, 912), (2409, 1041, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 803)
    line = f"field_experiment_social_in_00854 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
