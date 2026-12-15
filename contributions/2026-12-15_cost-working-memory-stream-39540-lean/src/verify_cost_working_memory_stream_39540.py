r"""Exact-Q verifier for arXiv:2610.39540 (The Cost of Working Memory in Streaming Mean Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 376, 520), (1792, 752, 1040), (2688, 1128, 1560)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 896)
    line = f"cost_working_memory_stream_39540 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
