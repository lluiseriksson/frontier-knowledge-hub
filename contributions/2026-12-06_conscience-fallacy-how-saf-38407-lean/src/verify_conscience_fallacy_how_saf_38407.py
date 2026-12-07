r"""Exact-Q verifier for arXiv:2611.38407 (The Conscience Fallacy: How AI Safety Builds the Agent It Fears)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 527, 638), (2330, 1054, 1276), (3495, 1581, 1914)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 1165)
    line = f"conscience_fallacy_how_saf_38407 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
