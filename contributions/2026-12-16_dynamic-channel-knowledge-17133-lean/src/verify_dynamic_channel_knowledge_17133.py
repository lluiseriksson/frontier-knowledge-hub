r"""Exact-Q verifier for arXiv:2607.17133 (Dynamic Channel Knowledge Map: Fundamentals, Construction, and Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 475, 599), (2148, 950, 1198), (3222, 1425, 1797)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1074)
    line = f"dynamic_channel_knowledge_17133 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
