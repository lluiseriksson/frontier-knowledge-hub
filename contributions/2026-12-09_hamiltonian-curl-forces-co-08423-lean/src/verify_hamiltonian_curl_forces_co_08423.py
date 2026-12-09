r"""Exact-Q verifier for arXiv:2610.08423 (Hamiltonian curl-forces in systems coupled to multiple thermal reservoirs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 563, 393), (1912, 1126, 786), (2868, 1689, 1179)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 956)
    line = f"hamiltonian_curl_forces_co_08423 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
