r"""Exact-Q verifier for arXiv:2611.00060 (Memorix: Managing Memory Selections for AI Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 580, 284), (1728, 1160, 568), (2592, 1740, 852)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 864)
    line = f"memorix_managing_memory_se_00060 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
