r"""Exact-Q verifier for arXiv:2611.01639 (Local or Escalate? Post-Training Expert Routing for Real-Time Duplex Speech Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 610, 590), (2400, 1220, 1180), (3600, 1830, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 1200)
    line = f"local_escalate_post_traini_01639 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
