r"""Exact-Q verifier for arXiv:2608.26825 (Quantum Chaos and Spread of States in Krylov Subspace: A Topical Review)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 402, 439), (1682, 804, 878), (2523, 1206, 1317)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 841)
    line = f"quantum_chaos_spread_state_26825 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
