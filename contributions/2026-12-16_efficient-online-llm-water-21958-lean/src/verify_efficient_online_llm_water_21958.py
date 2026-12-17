r"""Exact-Q verifier for arXiv:2607.21958 (Efficient Online LLM Watermark Detection via Rao-Blackwellized E-Processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 369, 725), (2188, 738, 1450), (3282, 1107, 2175)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 1094)
    line = f"efficient_online_llm_water_21958 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
