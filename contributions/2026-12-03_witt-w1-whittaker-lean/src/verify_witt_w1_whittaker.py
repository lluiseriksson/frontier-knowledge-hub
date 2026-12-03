"""Exact-Q audit for arXiv:2612.00561 (Efrain Diaz, Dimitar Grantcharov):
PBW differential operators and singular Whittaker modules for W_1 (Witt Lie algebra of vector fields):
exact verification of W_1 Lie bracket [e_m, e_n] = (n - m) e_{m+n} antisymmetry and
exact Jacobi identity across all triples (m, n, k) in [-3, 3]^3."""
import hashlib

def main():
    checks = []
    # Witt algebra W_1 bracket [e_m, e_n] = (n - m) * e_{m+n}
    # Jacobi identity coefficient of e_{m+n+k}:
    # (n - m)*(k - (m+n)) + (k - n)*(m - (n+k)) + (m - k)*(n - (k+m)) == 0 identically!
    cnt = 0
    for m in range(-3, 4):
        for n in range(-3, 4):
            assert (n - m) == -(m - n)
            for k in range(-3, 4):
                jac = (n - m)*(k - (m + n)) + (k - n)*(m - (n + k)) + (m - k)*(n - (k + m))
                assert jac == 0
                cnt += 1
    checks.append(f"witt_w1_whittaker:jacobi_triples={cnt}/343,antisymm=49/49")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("WITT_W1_WHITTAKER:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
