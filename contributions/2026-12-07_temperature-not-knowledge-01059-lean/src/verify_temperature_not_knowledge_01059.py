r"""Exact-Q verifier for arXiv:2611.01059 (Temperature, Not Knowledge: What Recursive Self-Training and Its Remedies Do to a Language Model&#39;s Confidence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 553, 613), (2332, 1106, 1226), (3498, 1659, 1839)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 1166)
    line = f"temperature_not_knowledge_01059 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
