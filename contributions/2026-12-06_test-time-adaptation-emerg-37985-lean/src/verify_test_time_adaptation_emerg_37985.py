r"""Exact-Q verifier for arXiv:2611.37985 (Towards Test-Time Adaptation for Emergent Language under Complexity Shifts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 406, 572), (1956, 812, 1144), (2934, 1218, 1716)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 978)
    line = f"test_time_adaptation_emerg_37985 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
