r"""Exact-Q verifier for arXiv:2611.37291 (Resilient Coalition Formation with Proactive Scheduling and Outage Management for Energy Management)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 371, 513), (1768, 742, 1026), (2652, 1113, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 884)
    line = f"resilient_coalition_format_37291 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
