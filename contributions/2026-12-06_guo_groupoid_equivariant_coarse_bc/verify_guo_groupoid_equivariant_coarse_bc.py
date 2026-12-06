import hashlib
import json


def cyclic_product_groupoid_check():
    """Verify exact finite-model equivariant coarse groupoid relations G(X) <-> G(X,Gamma) x X."""
    checks = 0
    for g_ord in (3, 4, 5, 6):
        for fib in (2, 3, 4):
            # Space X = Z_g x {0,...,fib-1}, free isometric Z_g action h.(a, j) = (a+h mod g, j)
            X = [(a, j) for a in range(g_ord) for j in range(fib)]
            # Quotient X / Gamma has size fib
            assert len(X) == g_ord * fib

            def dist(p, q):
                d_cyc = min((p[0] - q[0]) % g_ord, (q[0] - p[0]) % g_ord)
                return d_cyc + abs(p[1] - q[1])

            # Check G-invariance and bounded geometry ball sizes
            for R in (0, 1, 2):
                E_R = [(p, q) for p in X for q in X if dist(p, q) <= R]
                # Translation invariance: (h.p, h.q) in E_R iff (p, q) in E_R
                for p, q in E_R[:min(len(E_R), 20)]:
                    for h in range(g_ord):
                        hp = ((p[0] + h) % g_ord, p[1])
                        hq = ((q[0] + h) % g_ord, q[1])
                        assert dist(hp, hq) == dist(p, q) <= R
                        checks += 1

                # Orbit space G_R(X, Gamma) = E_R / diagonal Gamma action
                orbits = set()
                for (a1, j1), (a2, j2) in E_R:
                    # Canonical representative: shift a1 to 0
                    orbits.add(((a2 - a1) % g_ord, j1, j2))
                # Since Gamma acts freely, every orbit in E_R has size |Gamma|!
                assert len(E_R) == g_ord * len(orbits)

                # Verify transformation groupoid bijection:
                # G_R(X, Gamma) ltimes X = { (orbit, p) : target_orbit(orbit) == pi(p) }
                # Here anchor maps orbit ((da, j1, j2)) -> j1, and pi(a1, j1) = j1
                semidirect = []
                for orb in orbits:
                    da, j1, j2 = orb
                    for a1 in range(g_ord):
                        p = (a1, j1)
                        q = ((a1 + da) % g_ord, j2)
                        semidirect.append((p, q))
                assert len(semidirect) == len(E_R)
                assert set(semidirect) == set(E_R)
                checks += 3
    return checks


def coarse_hilbert_neg_type_check():
    """Verify conditionally negative-type kernel identity K(x,y) = ||f(x)-f(y)||^2 on Z^2 -> Z^2."""
    checks = 0
    # Take finite box in Z^2 and non-equivariant coarse embedding f(x,y) = (2*x + 1, y*y if ... no linear/box shift)
    # Wait: use twisted coarse map f(x, y) = (x + (x % 2), y) (quasi-isometric, breaks Z^2 symmetry at parity!)
    pts = [(x, y) for x in range(-2, 3) for y in range(-2, 3)]

    def f(pt):
        x, y = pt
        return (x + (x % 2), y)

    def psi(p, q):
        fp, fq = f(p), f(q)
        return (fp[0] - fq[0]) ** 2 + (fp[1] - fq[1]) ** 2

    # Check conditionally negative-type condition: sum_{i,j} c_i c_j psi(p_i, p_j) <= 0 whenever sum c_i = 0
    subset = pts[:6]
    weight_tuples = [
        (1, -1, 0, 0, 0, 0),
        (2, -1, -1, 0, 0, 0),
        (1, 2, -3, 0, 0, 0),
        (1, -1, 1, -1, 1, -1),
        (3, -1, -1, -1, 0, 0),
    ]
    for cs in weight_tuples:
        assert sum(cs) == 0
        q_form = sum(cs[i] * cs[j] * psi(subset[i], subset[j]) for i in range(6) for j in range(6))
        # Since psi(p,q) = ||f(p)-f(q)||^2, sum c_i c_j ||f(p_i)-f(p_j)||^2 = -2 ||sum c_i f(p_i)||^2 <= 0!
        vec0 = sum(cs[i] * f(subset[i])[0] for i in range(6))
        vec1 = sum(cs[i] * f(subset[i])[1] for i in range(6))
        expected = -2 * (vec0 * vec0 + vec1 * vec1)
        assert q_form == expected <= 0
        checks += 2
    return checks


def main():
    c1 = cyclic_product_groupoid_check()
    c2 = coarse_hilbert_neg_type_check()
    total = c1 + c2
    payload = {
        "paper": "2604.25595",
        "author": "Liang Guo",
        "groupoid_checks": c1,
        "neg_type_checks": c2,
        "total_checks": total,
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    print("PAPER=2604.25595")
    print(f"TOTAL_CHECKS={total}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
