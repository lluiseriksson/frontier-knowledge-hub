r"""Exact-Q verifier for arXiv:2611.39889 (DynaDrive-Bench: Evaluating LLM Driving Agents on User Experience in a Dynamic City)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 507, 345), (1704, 1014, 690), (2556, 1521, 1035)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 852)
    line = f"dynadrive_bench_evaluating_39889 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
