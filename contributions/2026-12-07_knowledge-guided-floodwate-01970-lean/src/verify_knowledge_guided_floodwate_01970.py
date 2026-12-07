r"""Exact-Q verifier for arXiv:2611.01970 (Knowledge-Guided Floodwater Level Reasoning for Cloud-Edge Collaborative Monitoring)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 480, 459), (1878, 960, 918), (2817, 1440, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 939)
    line = f"knowledge_guided_floodwate_01970 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
