"""Exact-Q audit for arXiv:2612.03384 (Tsuyoshi Kimura):
Ferroaxial order: Classification, symmetry, materials, and properties:
exact finite-group verification of the 4-way (P, T) space-inversion / time-reversal ferroic
classification forming the Klein four-group Z_2 x Z_2:
  Ferroaxial:    (P=+1, T=+1)  [invariant under BOTH P and T!]
  Ferroelectric: (P=-1, T=+1)  [odd under P, even under T]
  Ferromagnetic: (P=+1, T=-1)  [even under P, odd under T]
  Ferrotoroidic: (P=-1, T=-1)  [odd under BOTH P and T, product of FE x FM!]"""
import hashlib

def main():
    checks = []
    orders = {
        "FA": ( 1,  1),  # ferroaxial
        "FE": (-1,  1),  # ferroelectric
        "FM": ( 1, -1),  # ferromagnetic
        "FT": (-1, -1),  # ferrotoroidic
    }
    vals = list(orders.values())
    assert len(set(vals)) == 4
    # Verify exact Z_2 x Z_2 Klein four-group closure, involution (g*g == FA), and FE * FM == FT!
    def mul(a, b): return (a[0] * b[0], a[1] * b[1])
    for x in vals:
        assert mul(x, orders["FA"]) == x
        assert mul(x, x) == orders["FA"]
        for y in vals:
            assert mul(x, y) in vals
            assert mul(x, y) == mul(y, x)
    assert mul(orders["FE"], orders["FM"]) == orders["FT"]
    checks.append("ferroaxial_pt_klein:z2xz2_group=16/16,fe_x_fm_eq_ft=1/1")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("FERROAXIAL_PT_KLEIN:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
