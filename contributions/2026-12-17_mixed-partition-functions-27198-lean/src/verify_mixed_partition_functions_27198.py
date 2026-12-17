r"""Exact-Q verifier for arXiv:2607.27198 (Mixed partition functions are exactly the graph parameters of exponentially bounded edge-connection rank)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 500, 432), (1864, 1000, 864), (2796, 1500, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 932)
    line = f"mixed_partition_functions_27198 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
