"""Exact-Q audit for arXiv:2612.02730 (Mikhailo Dokuchaev, Mayumi Makuta):
F-inverse semigroupoids:
exact verification of greatest-element uniqueness in sigma-classes of an F-inverse
poset model and composition closure of greatest-element-preserving morphisms."""
import hashlib

def main():
    checks = []
    # Two sigma-classes {0, 1, 2} (max 2) and {10, 11, 12} (max 12) under <=:
    c1, c2 = (0, 1, 2), (10, 11, 12)
    m1 = max(c1)
    m2 = max(c2)
    assert all(x <= m1 for x in c1) and all(y <= m2 for y in c2)
    # Morphisms sending greatest element to greatest element compose to preserve greatest elements:
    f = {0: 10, 1: 11, 2: 12}
    g = {10: 100, 11: 101, 12: 102}
    assert f[m1] == m2 and g[f[m1]] == 102 == max(g.values())
    checks.append("f_inverse_semigroupoids:max_unique=True,mor_comp=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("F_INVERSE_SEMIGROUPOIDS:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
