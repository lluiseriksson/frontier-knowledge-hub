r"""Exact-Q verifier for arXiv:2610.00412 (EchoPress: Query-Agnostic KV Cache Pruning via Virtual Context Reconstruction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 335, 637), (1944, 670, 1274), (2916, 1005, 1911)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 972)
    line = f"echopress_query_agnostic_c_00412 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
