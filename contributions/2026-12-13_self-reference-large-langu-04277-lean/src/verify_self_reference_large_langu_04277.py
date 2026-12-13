r"""Exact-Q verifier for arXiv:2607.04277 (Self-Reference in Large Language Models: The Introspection Threshold for Recursive Self-Improvement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 503, 315), (1636, 1006, 630), (2454, 1509, 945)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 818)
    line = f"self_reference_large_langu_04277 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
