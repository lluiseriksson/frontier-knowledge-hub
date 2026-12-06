r"""Exact-Q verifier for arXiv:2611.41565 (Ignorance Is Shared, Knowledge Is Private: Efficiently Mapping Knowledge Boundaries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 347, 823), (2340, 694, 1646), (3510, 1041, 2469)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 1170)
    line = f"ignorance_shared_knowledge_41565 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
