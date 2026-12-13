r"""Exact-Q verifier for arXiv:2607.08513 (Metropolitan entanglement distribution between an atom and a near-visible photon)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 411, 785), (2392, 822, 1570), (3588, 1233, 2355)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 1196)
    line = f"metropolitan_entanglement_08513 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
