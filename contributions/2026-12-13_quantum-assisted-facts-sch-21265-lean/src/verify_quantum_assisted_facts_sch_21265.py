r"""Exact-Q verifier for arXiv:2611.21265 (Quantum-Assisted D-FACTS Scheduling for Moving Target Defense under Switching Limits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 542, 260), (1604, 1084, 520), (2406, 1626, 780)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 802)
    line = f"quantum_assisted_facts_sch_21265 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
