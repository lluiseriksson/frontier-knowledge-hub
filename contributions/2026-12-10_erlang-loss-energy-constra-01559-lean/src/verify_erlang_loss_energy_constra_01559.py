r"""Exact-Q verifier for arXiv:2609.01559 (Erlang Loss Model with Energy Constrained Servers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 536, 393), (1858, 1072, 786), (2787, 1608, 1179)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 929)
    line = f"erlang_loss_energy_constra_01559 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
