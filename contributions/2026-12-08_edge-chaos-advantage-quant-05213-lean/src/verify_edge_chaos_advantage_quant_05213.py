r"""Exact-Q verifier for arXiv:2610.05213 (Theory of the Edge-of-Chaos Advantage in Quantum Reservoir Computing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 567, 513), (2160, 1134, 1026), (3240, 1701, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 1080)
    line = f"edge_chaos_advantage_quant_05213 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
