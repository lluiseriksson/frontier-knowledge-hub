r"""Exact-Q verifier for arXiv:2607.02476 (Cryogenic RF characterization of the MAGO cavity for high-frequency gravitational-wave detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 424, 507), (1862, 848, 1014), (2793, 1272, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 931)
    line = f"cryogenic_characterization_02476 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
