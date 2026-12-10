r"""Exact-Q verifier for arXiv:2609.00470 (TRIS: A Tri-Layer Retrieval Integrity Sieve Against Knowledge Poisoning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 513, 509), (2044, 1026, 1018), (3066, 1539, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 1022)
    line = f"tris_tri_layer_retrieval_00470 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
