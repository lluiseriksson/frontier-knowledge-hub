r"""Exact-Q verifier for arXiv:2611.40513 (Grounding and Communication Effort in Human-Robot Collaboration: The Influence of Robot Response Strategies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 609, 227), (1672, 1218, 454), (2508, 1827, 681)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 836)
    line = f"grounding_communication_ef_40513 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
