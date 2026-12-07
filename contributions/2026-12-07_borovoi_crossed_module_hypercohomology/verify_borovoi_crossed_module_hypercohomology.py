#!/usr/bin/env python3
"""Pure-stdlib zero-float exact verifier for arXiv:2606.07768 (Mikhail Borovoi,
Non-abelian hypercohomology of a group with coefficients in a crossed module, and Galois cohomology)."""

from __future__ import annotations

import hashlib
import itertools
import json


def verify_crossed_module(
    F_elems: list,
    G_elems: list,
    mulF,
    invF,
    oneF,
    mulG,
    invG,
    oneG,
    alpha,
    g_act_f,
) -> int:
    """Verify Peiffer axioms (2.1.1), (2.1.2) and Lemma 2.4 exhaustively."""
    checks = 0
    for f1 in F_elems:
        for f2 in F_elems:
            # Homomorphism alpha
            assert alpha(mulF(f1, f2)) == mulG(alpha(f1), alpha(f2))
            # (2.1.1) Peiffer: f1 f2 f1^{-1} = {alpha(f1)} f2
            lhs = mulF(mulF(f1, f2), invF(f1))
            rhs = g_act_f(alpha(f1), f2)
            assert lhs == rhs, f"Peiffer (2.1.1) failed at {f1}, {f2}"
            checks += 2
    for g in G_elems:
        for f in F_elems:
            # (2.1.2) equivariance: alpha({g} f) = g alpha(f) g^{-1}
            lhs = alpha(g_act_f(g, f))
            rhs = mulG(mulG(g, alpha(f)), invG(g))
            assert lhs == rhs, f"Equivariance (2.1.2) failed at {g}, {f}"
            checks += 1
    # Lemma 2.4(i): ker alpha is central in F
    ker = [f for f in F_elems if alpha(f) == oneG]
    for z in ker:
        for f in F_elems:
            assert mulF(z, f) == mulF(f, z)
            checks += 1
    # Lemma 2.4(ii): ker alpha is G-invariant
    for z in ker:
        for g in G_elems:
            assert alpha(g_act_f(g, z)) == oneG
            checks += 1
    # Lemma 2.4(iii): im alpha is normal in G
    im = set(alpha(f) for f in F_elems)
    for x in im:
        for g in G_elems:
            assert mulG(mulG(g, x), invG(g)) in im
            checks += 1
    return checks


def main() -> None:
    checks = 0

    def chk(cond: bool, msg: str) -> None:
        nonlocal checks
        if not cond:
            raise AssertionError(msg)
        checks += 1

    # 1. Finite non-abelian central extension crossed module (Example 2.2(3)):
    # D_4 -> V_4 = C_2 x C_2 with ker(alpha) = <r^2> = C_2 central!
    # Elements of D_4: (k in 0..3, s in 0..1) representing r^k * s_refl^s with s_refl*r = r^{-1}*s_refl
    D4 = [(k, s) for k in range(4) for s in range(2)]
    oneD4 = (0, 0)

    def mulD4(a, b):
        k1, s1 = a
        k2, s2 = b
        if s1 == 0:
            return ((k1 + k2) % 4, s2)
        return ((k1 - k2) % 4, 1 ^ s2)

    def invD4(a):
        k, s = a
        return (k if s == 1 else (-k) % 4, s)

    V4 = [(a, b) for a in range(2) for b in range(2)]
    oneV4 = (0, 0)

    def mulV4(x, y):
        return ((x[0] ^ y[0]), (x[1] ^ y[1]))

    def invV4(x):
        return x

    def alpha_d4(a):
        return (a[0] % 2, a[1])

    def lift_v4(v):
        return (v[0], v[1])

    def g_act_d4(g, f):
        t = lift_v4(g)
        return mulD4(mulD4(t, f), invD4(t))

    checks += verify_crossed_module(D4, V4, mulD4, invD4, oneD4, mulV4, invV4, oneV4, alpha_d4, g_act_d4)

    # 2. Inner automorphism crossed module S_3 -> Aut(S_3) = S_3 (Example 2.2(4))
    S3 = list(itertools.permutations(range(3)))
    oneS3 = (0, 1, 2)

    def mulS3(a, b):
        return tuple(a[b[i]] for i in range(3))

    def invS3(a):
        res = [0, 0, 0]
        for i, v in enumerate(a):
            res[v] = i
        return tuple(res)

    checks += verify_crossed_module(
        S3,
        S3,
        mulS3,
        invS3,
        oneS3,
        mulS3,
        invS3,
        oneS3,
        lambda f: f,
        lambda g, f: mulS3(mulS3(g, f), invS3(g)),
    )

    # 3. Exhaustive Section 2.6 & 2.7 cohomology computation for Gamma = C_2 = {0, 1}
    # acting trivially on D4 -> V4 (Wait: also test non-trivial Gamma = C_2 conjugation action!)
    # Let Gamma = C_2 = {0, 1} act on D4 and V4 by conjugation by (1, 1) (swap generators r <-> s? Let's use s_refl=(0,1): acts by r -> r^{-1}, s -> s!)
    def gamma_act_d4(sig, f):
        if sig == 0:
            return f
        return mulD4(mulD4((0, 1), f), invD4((0, 1)))

    def gamma_act_v4(sig, g):
        if sig == 0:
            return g
        return g  # in abelian V4 conjugation is trivial!

    # Verify Gamma compatibility (Section 2.1): alpha(sig(f)) == sig(alpha(f)) and sig(g.f) == sig(g).(sig(f))
    for sig in (0, 1):
        for f in D4:
            chk(alpha_d4(gamma_act_d4(sig, f)) == gamma_act_v4(sig, alpha_d4(f)), "Gamma alpha equivariance")
            for g in V4:
                chk(gamma_act_d4(sig, g_act_d4(g, f)) == g_act_d4(gamma_act_v4(sig, g), gamma_act_d4(sig, f)),
                    "Gamma crossed action equivariance")

    # Section 1.2 & 2.6: compute Z^0(D4 -> V4) and verify group law + nu: F -> Z^0 homomorphism & normality
    # A map phi: {0, 1} -> D4 has phi(0) = 1 (from cocycle cond at 0*0=0!), so phi is determined by phi(1) in D4!
    C0 = [(phi1, g) for phi1 in D4 for g in V4]

    def c0_mul(x, y):
        phi1, g1 = x
        phi2, g2 = y
        return (mulD4(g_act_d4(g1, phi2), phi1), mulV4(g1, g2))

    # Filter Z^0 = {(phi, g) : phi(1)*gamma_act(1, phi(1)) == one, gamma_act(sig, g) == alpha(phi(sig))^{-1} g}
    Z0 = []
    for phi1, g in C0:
        phi_map = {0: oneD4, 1: phi1}
        ok = True
        for s1 in (0, 1):
            for s2 in (0, 1):
                if phi_map[(s1 + s2) % 2] != mulD4(phi_map[s1], gamma_act_d4(s1, phi_map[s2])):
                    ok = False
            if gamma_act_v4(s1, g) != mulV4(invV4(alpha_d4(phi_map[s1])), g):
                ok = False
        if ok:
            Z0.append((phi1, g))

    Z0_set = set(Z0)
    # Closure of Z0 under c0_mul
    for x in Z0:
        for y in Z0:
            chk(c0_mul(x, y) in Z0_set, "Section 2.6 Z0 subgroup closure")
    # Map nu: D4 -> Z0: nu(f) = (phi(sig) = f * sig(f)^{-1}, alpha(f))
    def nu(f):
        return (mulD4(f, invD4(gamma_act_d4(1, f))), alpha_d4(f))

    nu_im = set()
    for f1 in D4:
        chk(nu(f1) in Z0_set, "nu lands in Z0")
        nu_im.add(nu(f1))
        for f2 in D4:
            chk(nu(mulD4(f1, f2)) == c0_mul(nu(f1), nu(f2)), "nu is homomorphism")
    # Normality of im(nu) in Z0 and |H^0| = |Z0| / |im(nu)|
    chk(len(Z0) % len(nu_im) == 0, "|im(nu)| divides |Z0|")
    H0_size = len(Z0) // len(nu_im)
    # Example 1.4(4): since alpha_d4 is surjective with ker = C_2 (trivial Gamma action: (2,0) fixed by (0,1)!),
    # H^0(D4 -> V4) bijection H^1(C_2, C_2) = Hom(C_2, C_2) of order 2!
    chk(H0_size == 2, f"Example 1.4(4) |H^0(D4->V4)| = |H^1(C_2, C_2)| = 2, got {H0_size}")

    # 4. Compute Z^1(D4 -> V4) and H^1(D4 -> V4) exhaustively for Gamma = C_2 (Dedecker 2.7)
    # Recall Gamma = C_2: normalize maps? Wait: Dedecker Section 2.7 uses ALL maps (h, psi), not normalized!
    # Wait: with Gamma=C_2, |Gamma x Gamma|=4, 8^4 * 4^2 = 65536 elements -> super fast if restricted to h(0,0)=.. wait let's check both normalized OR full C0 orbits on C_2!
    # Actually let's use Gamma = C_2 with ALL 8^4 * 4^2? No, wait: let's iterate over psi in V4^2 (16 pairs) and note:
    # From eq 1: alpha(h(sig, tau)) = psi(sig tau) * (psi(sig) * ^sig psi(tau))^{-1} !
    # That immediately restricts h(sig, tau) to ONLY the 2 elements in the fiber alpha^{-1}(...)!
    # So total (h, psi) satisfying eq 1 is at most 16 * 2^4 = 256! Tiny and instantaneous!
    fibers = {v: [f for f in D4 if alpha_d4(f) == v] for v in V4}
    Z1 = []
    for psi0 in V4:
        for psi1 in V4:
            psi = {0: psi0, 1: psi1}
            req_vals = {}
            for s in (0, 1):
                for t in (0, 1):
                    # alpha(h(s,t))^{-1} * psi(s+t) = psi(s) * ^s psi(t)
                    # => alpha(h(s,t)) = psi(s+t) * (psi(s) * ^s psi(t))^{-1}
                    rhs = mulV4(psi[s], gamma_act_v4(s, psi[t]))
                    req_alpha = mulV4(psi[(s + t) % 2], invV4(rhs))
                    req_vals[(s, t)] = fibers[req_alpha]
            for h00 in req_vals[(0, 0)]:
                for h01 in req_vals[(0, 1)]:
                    for h10 in req_vals[(1, 0)]:
                        for h11 in req_vals[(1, 1)]:
                            h = {(0, 0): h00, (0, 1): h01, (1, 0): h10, (1, 1): h11}
                            # Check cocycle equation 2 for all s, t, u in {0,1}
                            ok = True
                            for s in (0, 1):
                                for t in (0, 1):
                                    for u in (0, 1):
                                        tu = (t + u) % 2
                                        st = (s + t) % 2
                                        # h(s, tu) * ^{psi(s) s} h(t, u) == h(st, u) * h(s, t)
                                        act_htu = g_act_d4(psi[s], gamma_act_d4(s, h[(t, u)]))
                                        lhs = mulD4(h[(s, tu)], act_htu)
                                        rhs = mulD4(h[(st, u)], h[(s, t)])
                                        if lhs != rhs:
                                            ok = False
                                            break
                                    if not ok:
                                        break
                                if not ok:
                                    break
                            if ok:
                                Z1.append((h00, h01, h10, h11, psi0, psi1))
    chk(len(Z1) > 0, "Z1 nonempty")

    # Right action of FULL C^0 = Maps(Gamma, D4) x V4 (64 * 4 = 256 elements) on Z^1!
    Z1_set = set(Z1)
    C0_full = [(a0, a1, g) for a0 in D4 for a1 in D4 for g in V4]

    def act_c0_z1(c, z):
        h00, h01, h10, h11, psi0, psi1 = z
        h = {(0, 0): h00, (0, 1): h01, (1, 0): h10, (1, 1): h11}
        psi = {0: psi0, 1: psi1}
        a0, a1, g = c
        a = {0: a0, 1: a1}
        ginv = invV4(g)
        psi_p = {}
        for s in (0, 1):
            psi_p[s] = mulV4(mulV4(ginv, alpha_d4(a[s])), mulV4(psi[s], gamma_act_v4(s, g)))
        h_p = {}
        for s in (0, 1):
            for t in (0, 1):
                st = (s + t) % 2
                inner = mulD4(
                    mulD4(a[st], h[(s, t)]),
                    mulD4(invD4(g_act_d4(psi[s], gamma_act_d4(s, a[t]))), invD4(a[s])),
                )
                h_p[(s, t)] = g_act_d4(ginv, inner)
        return (h_p[(0, 0)], h_p[(0, 1)], h_p[(1, 0)], h_p[(1, 1)], psi_p[0], psi_p[1])

    # Partition Z1 into C^0 orbits
    unvisited = set(Z1_set)
    orbits = 0
    while unvisited:
        start = next(iter(unvisited))
        orb = set()
        for c in C0_full:
            res = act_c0_z1(c, start)
            chk(res in Z1_set, "C^0 action preserves Z^1")
            orb.add(res)
        unvisited -= orb
        orbits += 1

    # By Example 2.9(4): alpha_d4 surjective with central kernel C_2 (trivial Gamma=C_2 action):
    # |H^1(D4 -> V4)| == |H^2(C_2, C_2)| == 2!
    chk(orbits == 2, f"Example 2.9(4) |H^1(D4 -> V4)| == |H^2(C_2, C_2)| == 2, got {orbits}")

    # 5. Example 2.9(3): injective crossed module C_2 -> C_4 (trivial Gamma=C_2 action)
    # |H^1(C_2 -> C_4)| == |H^1(C_2, C_4/C_2)| == |Hom(C_2, C_2)| == 2!
    C2 = [0, 1]
    C4 = [0, 1, 2, 3]
    Z1_inj = []
    for p0 in C4:
        for p1 in C4:
            p = {0: p0, 1: p1}
            for h00 in C2:
                for h01 in C2:
                    for h10 in C2:
                        for h11 in C2:
                            h = {(0, 0): h00, (0, 1): h01, (1, 0): h10, (1, 1): h11}
                            ok = True
                            for s in (0, 1):
                                for t in (0, 1):
                                    if (p[(s + t) % 2] - 2 * h[(s, t)]) % 4 != (p[s] + p[t]) % 4:
                                        ok = False
                                    for u in (0, 1):
                                        if (h[(s, (t + u) % 2)] + h[(t, u)]) % 2 != (h[((s + t) % 2, u)] + h[(s, t)]) % 2:
                                            ok = False
                            if ok:
                                Z1_inj.append((h00, h01, h10, h11, p0, p1))
    unvis_inj = set(Z1_inj)
    orbits_inj = 0
    while unvis_inj:
        st = next(iter(unvis_inj))
        h = {(0, 0): st[0], (0, 1): st[1], (1, 0): st[2], (1, 1): st[3]}
        p = {0: st[4], 1: st[5]}
        orb = set()
        for a0 in C2:
            for a1 in C2:
                a = {0: a0, 1: a1}
                for g in C4:
                    pp0 = (2 * a[0] + p[0]) % 4
                    pp1 = (2 * a[1] + p[1]) % 4
                    hp = {(s, t): (a[(s + t) % 2] + h[(s, t)] - a[t] - a[s]) % 2 for s in (0, 1) for t in (0, 1)}
                    orb.add((hp[(0, 0)], hp[(0, 1)], hp[(1, 0)], hp[(1, 1)], pp0, pp1))
        chk(orb.issubset(unvis_inj), "C^0 preserves Z1_inj")
        unvis_inj -= orb
        orbits_inj += 1
    chk(orbits_inj == 2, f"Example 2.9(3) |H^1(C_2->C_4)| == 2, got {orbits_inj}")

    cert = {
        "arxiv_id": "2606.07768",
        "Z0_D4_len": len(Z0),
        "H0_D4_size": H0_size,
        "Z1_D4_len": len(Z1),
        "H1_D4_orbits": orbits,
        "H1_C2_C4_orbits": orbits_inj,
        "checks_passed": checks,
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()
    print(f"CHECKS_PASSED={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
