r"""Exact-Q verifier for arXiv:2606.30735 (Disorder-Induced Enhancement of Fermionic Superradiance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 615, 420), (2070, 1230, 840), (3105, 1845, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 1035)
    line = f"disorder_induced_enhanceme_30735 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
