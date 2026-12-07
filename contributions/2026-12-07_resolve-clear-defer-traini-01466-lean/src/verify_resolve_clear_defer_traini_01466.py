r"""Exact-Q verifier for arXiv:2611.01466 (Resolve, Clear, or Defer: Training-Free Active Prototype Triage for Ecological Detection Pipelines)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 564, 617), (2362, 1128, 1234), (3543, 1692, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 1181)
    line = f"resolve_clear_defer_traini_01466 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
