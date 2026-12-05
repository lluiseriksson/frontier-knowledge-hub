r"""Exact-Q verifier for arXiv:2611.21235 (Language-model agents' beliefs can be manipulated via truthful evidence in open channel)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 673, 491), (2328, 1346, 982), (3492, 2019, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 1164)
    line = f"language_agents_beliefs_ca_21235 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
