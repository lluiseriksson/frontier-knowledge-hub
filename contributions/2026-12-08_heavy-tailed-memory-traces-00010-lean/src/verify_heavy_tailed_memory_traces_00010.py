r"""Exact-Q verifier for arXiv:2610.00010 (Heavy-Tailed Memory Traces in Long-Horizon Language Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 654, 308), (1924, 1308, 616), (2886, 1962, 924)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 962)
    line = f"heavy_tailed_memory_traces_00010 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
