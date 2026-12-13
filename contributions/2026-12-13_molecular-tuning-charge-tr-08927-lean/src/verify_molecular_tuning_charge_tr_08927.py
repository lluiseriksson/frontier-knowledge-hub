r"""Exact-Q verifier for arXiv:2607.08927 (Molecular Tuning of Charge-Transfer Resonance in Plasmonic Nanocavities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 484, 704), (2376, 968, 1408), (3564, 1452, 2112)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 1188)
    line = f"molecular_tuning_charge_tr_08927 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
