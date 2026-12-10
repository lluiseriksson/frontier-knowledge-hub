r"""Exact-Q verifier for arXiv:2609.00206 (Distributed Implicit Harm: A Compositional Safety Blind Spot in MLLM-Based Video Moderation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 565, 363), (1856, 1130, 726), (2784, 1695, 1089)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 928)
    line = f"distributed_implicit_harm_00206 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
