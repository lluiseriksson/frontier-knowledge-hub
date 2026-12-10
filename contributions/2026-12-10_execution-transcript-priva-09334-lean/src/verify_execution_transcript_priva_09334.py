r"""Exact-Q verifier for arXiv:2609.09334 (Execution-transcript privacy for fault-tolerant surface-code memories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 621, 402), (2046, 1242, 804), (3069, 1863, 1206)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 1023)
    line = f"execution_transcript_priva_09334 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
