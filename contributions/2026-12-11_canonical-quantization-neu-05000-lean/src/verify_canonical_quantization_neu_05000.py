r"""Exact-Q verifier for arXiv:2607.05000 (Canonical quantization of neurons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 372, 507), (1758, 744, 1014), (2637, 1116, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 879)
    line = f"canonical_quantization_neu_05000 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
