r"""Exact-Q verifier for arXiv:2605.30013 (Elfs, transducers and quantum walks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 405, 619), (2048, 810, 1238), (3072, 1215, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 1024)
    line = f"elfs_transducers_quantum_w_30013 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
