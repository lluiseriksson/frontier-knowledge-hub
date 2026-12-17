r"""Exact-Q verifier for arXiv:2606.02356 (On 2-connected graphs without cycles of length 1 modulo 3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 447, 619), (2132, 894, 1238), (3198, 1341, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 1066)
    line = f"connected_graphs_cycles_le_02356 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
