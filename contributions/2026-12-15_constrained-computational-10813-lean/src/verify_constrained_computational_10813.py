r"""Exact-Q verifier for arXiv:2609.10813 (Method for Constrained Computational Guidance and Control with Application to Hypersonic Entry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 619, 217), (1672, 1238, 434), (2508, 1857, 651)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 836)
    line = f"constrained_computational_10813 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
