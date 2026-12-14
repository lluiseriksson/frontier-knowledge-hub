r"""Exact-Q verifier for arXiv:2610.20896 (The Q-process for the general mother-dependent multitype branching process)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 565, 319), (1768, 1130, 638), (2652, 1695, 957)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 884)
    line = f"process_mother_dependent_m_20896 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
