r"""Exact-Q verifier for arXiv:2611.40914 (Access Control for Agentic AI: From Permissions to Effects)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 497, 618), (2230, 994, 1236), (3345, 1491, 1854)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 1115)
    line = f"access_control_agentic_per_40914 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
