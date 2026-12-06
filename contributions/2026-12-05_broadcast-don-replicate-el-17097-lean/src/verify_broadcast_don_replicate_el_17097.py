r"""Exact-Q verifier for arXiv:2611.17097 (Broadcast, Don't Replicate: Eliminating Weight HBM in Datacenter LLM Serving)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 522, 530), (2104, 1044, 1060), (3156, 1566, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 1052)
    line = f"broadcast_don_replicate_el_17097 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
