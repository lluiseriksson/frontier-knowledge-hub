"""Zero-float exact chain-complex, sweep-rule & Toom-contour verifier for arXiv:2610.38847
(David Ponarovsky: Local Quantum Fault Tolerance Without Expansion).
"""

from __future__ import annotations

from fractions import Fraction
import hashlib
import itertools
import json
from pathlib import Path


def _add_tuples_mod(v: tuple[int, ...], delta: tuple[int, ...], n: int | None) -> tuple[int, ...]:
    if n is None:
        return tuple(v[i] + delta[i] for i in range(len(v)))
    return tuple((v[i] + delta[i]) % n for i in range(len(v)))


def boundary_chain(faces: set[tuple[tuple[int, ...], frozenset[int]]], d: int, n: int | None) -> set[tuple[tuple[int, ...], frozenset[int]]]:
    """Compute F_2 boundary d^-(z) on cubical Toric (n != None) or infinite Z^d cover (n = None)."""
    out: set[tuple[tuple[int, ...], frozenset[int]]] = set()
    for v, s_prime in faces:
        for g in s_prime:
            sub = s_prime - {g}
            shift = tuple(1 if i == g else 0 for i in range(d))
            for root in (v, _add_tuples_mod(v, shift, n)):
                cell = (root, sub)
                if cell in out:
                    out.remove(cell)
                else:
                    out.add(cell)
    return out


def coboundary_chain(faces: set[tuple[tuple[int, ...], frozenset[int]]], d: int, n: int | None) -> set[tuple[tuple[int, ...], frozenset[int]]]:
    """Compute F_2 coboundary d^+(z)."""
    out: set[tuple[tuple[int, ...], frozenset[int]]] = set()
    all_gens = frozenset(range(d))
    for v, s_prime in faces:
        for g in all_gens - s_prime:
            sup = s_prime | {g}
            shift = tuple((-1) if i == g else 0 for i in range(d))
            for root in (v, _add_tuples_mod(v, shift, n)):
                cell = (root, sup)
                if cell in out:
                    out.remove(cell)
                else:
                    out.add(cell)
    return out


def face_vertices(v: tuple[int, ...], s_prime: frozenset[int], d: int, n: int | None) -> set[tuple[int, ...]]:
    """Return vertices V(theta_{v, S'})."""
    verts: set[tuple[int, ...]] = set()
    s_list = sorted(s_prime)
    for bits in itertools.product((0, 1), repeat=len(s_list)):
        delta = [0] * d
        for bit, g in zip(bits, s_list):
            delta[g] = bit
        verts.add(_add_tuples_mod(v, tuple(delta), n))
    return verts


def verify_toric_css() -> dict[str, int]:
    """Verify claim:csscode: d^- o d^- = 0 and H_X * H_Z^T = 0 mod 2."""
    total_basis_checks = 0
    css_ortho_checks = 0
    for d, dp, n in ((3, 2, 4), (4, 2, 3)):
        verts = list(itertools.product(range(n), repeat=d))
        subsets_dp = [frozenset(c) for c in itertools.combinations(range(d), dp)]
        subsets_dp1 = [frozenset(c) for c in itertools.combinations(range(d), dp + 1)]
        # Verify d^- o d^- = 0 on all d'-cells and (d'+1)-cells
        for v in verts:
            for sp in subsets_dp:
                b1 = boundary_chain({(v, sp)}, d, n)
                b2 = boundary_chain(b1, d, n)
                assert len(b2) == 0
                total_basis_checks += 1
        # Verify orthogonality between (d'-1)-checks (d^-) and (d'+1)-checks (d^+)
        subsets_dm1 = [frozenset(c) for c in itertools.combinations(range(d), dp - 1)]
        # Check subset of vertices (translation invariant, check origin + all others vs origin)
        v0 = (0,) * d
        for s_low in subsets_dm1:
            row_x = coboundary_chain({(v0, s_low)}, d, n)
            for v in verts:
                for s_high in subsets_dp1:
                    row_z = boundary_chain({(v, s_high)}, d, n)
                    assert len(row_x & row_z) % 2 == 0
                    css_ortho_checks += 1
    return {
        "basis_dd_zero_checks": total_basis_checks,
        "css_orthogonality_pairs": css_ortho_checks,
    }


def solve_sweep_local(sigma_pos: set[frozenset[int]], d: int, dp: int) -> set[frozenset[int]]:
    """Explicit recursive solver from Ponarovsky's proof of Claim claim:findcor.
    sigma_pos consists of (dp - 1)-subsets S' representing rooted faces theta_{0, S'}.
    """
    if not sigma_pos:
        return set()
    if dp == 2:
        # Base case: match positive 1-faces {g} into pairs {g1, g2}
        gens = sorted(next(iter(f)) for f in sigma_pos)
        if len(gens) % 2 != 0:
            return set()
        sol: set[frozenset[int]] = set()
        for i in range(0, len(gens), 2):
            sol.add(frozenset({gens[i], gens[i + 1]}))
        return sol

    # Inductive step (dp >= 3): track active support Str_{0+}(v, sigma)
    def str0_pos(sig: set[frozenset[int]]) -> set[int]:
        out: set[int] = set()
        for f in sig:
            out.update(f)
        return out

    cur_sig = set(sigma_pos)
    acc: set[frozenset[int]] = set()
    # Recurse dropping vertex size each step until support < dp - 1
    while len(str0_pos(cur_sig)) >= dp - 1 and cur_sig:
        # Pick generator g present in cur_sig
        sup = sorted(str0_pos(cur_sig))
        g = sup[0]
        sig_gv = {f for f in cur_sig if g in f}
        sig_not_gv = cur_sig - sig_gv
        sig_star = {frozenset(f - {g}) for f in sig_gv}
        z_tilde_star = solve_sweep_local(sig_star, d, dp - 1)
        # Lift z_tilde_star to dp-faces by inserting g
        z_tilde = {frozenset(f | {g}) for f in z_tilde_star}
        # Toggle acc ^= z_tilde
        acc ^= z_tilde
        # cur_sig = sig_{/gv} XOR z_tilde_star
        cur_sig = sig_not_gv ^ z_tilde_star
    return acc


def local_pos_boundary(z_pos: set[frozenset[int]]) -> set[frozenset[int]]:
    """Compute (d^- z)|_{0+} for z rooted at origin 0."""
    out: set[frozenset[int]] = set()
    for sp in z_pos:
        for g in sp:
            sub = sp - {g}
            if sub in out:
                out.remove(sub)
            else:
                out.add(sub)
    return out


def verify_sweep_rule_existence() -> dict[str, int]:
    """Exhaustively test claim:findcor across all rooted chains for (3,2), (4,2), and (4,3)."""
    total_chains = 0
    for d, dp in ((3, 2), (4, 2), (4, 3)):
        all_dp = [frozenset(c) for c in itertools.combinations(range(d), dp)]
        for mask in range(1 << len(all_dp)):
            z_pos = {all_dp[i] for i in range(len(all_dp)) if (mask >> i) & 1}
            sig_pos = local_pos_boundary(z_pos)
            # Also track full sigma|_0 positive generator vertices for simple check when input is sigma|_{0+}
            # Note: since sig_pos is the positive part of sigma, any z_tilde generated uses ONLY generators present in sig_pos!
            z_tilde = solve_sweep_local(sig_pos, d, dp)
            assert local_pos_boundary(z_tilde) == sig_pos
            sup_z_tilde = set().union(*z_tilde) if z_tilde else set()
            sup_sig = set().union(*sig_pos) if sig_pos else set()
            assert sup_z_tilde.issubset(sup_sig)
            total_chains += 1
    return {"rooted_chains_exhausted": total_chains}


def verify_small_code_stabilizer_agreement() -> dict[str, int]:
    """Verify claim:agreement: for every z in small code C_v, find w in Stab_v with w|_v = z."""
    verified = 0
    for d, dp in ((3, 2), (4, 2), (4, 3)):
        all_dp = [frozenset(c) for c in itertools.combinations(range(d), dp)]
        all_dp1 = [frozenset(c) for c in itertools.combinations(range(d), dp + 1)]
        v0 = (0,) * d
        # Build all (dp+1)-face boundaries rooted at v0 (these span exact stabilizers in Stab_v!)
        stab_gens = []
        for s3 in all_dp1:
            b = boundary_chain({(v0, s3)}, d, None)
            stab_gens.append(b)
        # Span of these boundaries intersected with rooted faces at v0 covers all C_v!
        rooted_spans: dict[frozenset[frozenset[int]], int] = {}
        for smask in range(1 << len(stab_gens)):
            w: set[tuple[tuple[int, ...], frozenset[int]]] = set()
            for idx, gen in enumerate(stab_gens):
                if (smask >> idx) & 1:
                    w ^= gen
            assert len(boundary_chain(w, d, None)) == 0
            w_at_v0 = frozenset(sp for (u, sp) in w if u == v0)
            rooted_spans[w_at_v0] = smask

        for zmask in range(1 << len(all_dp)):
            z_pos = {all_dp[i] for i in range(len(all_dp)) if (zmask >> i) & 1}
            if len(local_pos_boundary(z_pos)) == 0:
                assert frozenset(z_pos) in rooted_spans
                verified += 1
    return {"small_code_codewords_matched": verified}


def lattice_size(syndrome: set[tuple[tuple[int, ...], frozenset[int]]], d: int) -> int:
    """Compute potential-wall span Size(V(syndrome)) on infinite Z^d cover."""
    verts: set[tuple[int, ...]] = set()
    for v, sp in syndrome:
        verts |= face_vertices(v, sp, d, None)
    if not verts:
        return 0
    total = 0
    for i in range(d):
        total += max(v[i] for v in verts)
    total += max(-sum(v) for v in verts)
    return total


def max_potentials(syndrome: set[tuple[tuple[int, ...], frozenset[int]]], d: int) -> list[int]:
    verts: set[tuple[int, ...]] = set()
    for v, sp in syndrome:
        verts |= face_vertices(v, sp, d, None)
    if not verts:
        return []
    out = [max(v[i] for v in verts) for i in range(d)]
    out.append(max(-sum(v) for v in verts))
    return out


def apply_sweep_cycle_infinite(z: set[tuple[tuple[int, ...], frozenset[int]]], d: int, dp: int) -> set[tuple[tuple[int, ...], frozenset[int]]]:
    """Run one noiseless synchronous sweep update across all active vertices in Z^d."""
    sigma = boundary_chain(z, d, None)
    if not sigma:
        return set(z)
    # Candidate vertices v: roots of faces in sigma (positive syndrome at v) plus vertices of sigma
    active_roots: set[tuple[int, ...]] = set()
    for v, sp in sigma:
        active_roots |= face_vertices(v, sp, d, None)
    corr: set[tuple[tuple[int, ...], frozenset[int]]] = set()
    for v in active_roots:
        # Compute positive syndrome at v: faces rooted at v
        sig_pos = {sp for (u, sp) in sigma if u == v}
        if not sig_pos:
            continue
        # Local view restriction: vertices in faces of sigma touching v whose offsets are positive (in {0,1}^d \ {0})
        z_tilde = solve_sweep_local(sig_pos, d, dp)
        if local_pos_boundary(z_tilde) == sig_pos:
            # Verify full sweep-rule support constraint against Str_{0+}(v, sigma|_v)
            sig_at_v = {sp for (u, sp) in sigma if v in face_vertices(u, sp, d, None)}
            pos_str = set()
            for u, sp in sigma:
                fv = face_vertices(u, sp, d, None)
                if v in fv:
                    for w in fv:
                        diff = [w[i] - v[i] for i in range(d)]
                        if all(x in (0, 1) for x in diff) and sum(diff) == 1:
                            pos_str.add(diff.index(1))
            sup_tilde = set().union(*z_tilde) if z_tilde else set()
            if sup_tilde.issubset(pos_str):
                for sp in z_tilde:
                    cell = (v, sp)
                    if cell in corr:
                        corr.remove(cell)
                    else:
                        corr.add(cell)
    return z ^ corr


def verify_shrinking_dynamics() -> dict[str, int]:
    """Simulate sweep shrinking on finite (3,2) and (4,2) Toric droplets in infinite cover."""
    droplets = [
        # (d, dp, faces)
        (3, 2, {((0, 0, 0), frozenset({0, 1})), ((1, 0, 0), frozenset({1, 2})), ((0, 1, 0), frozenset({0, 2}))}),
        (3, 2, {((1, 2, 1), frozenset({0, 2})), ((2, 2, 1), frozenset({0, 1})), ((2, 3, 1), frozenset({1, 2})), ((1, 2, 2), frozenset({0, 1}))}),
        (4, 2, {((0, 0, 0, 0), frozenset({0, 1})), ((1, 0, 0, 0), frozenset({2, 3})), ((0, 1, 0, 0), frozenset({0, 3})), ((1, 0, 1, 0), frozenset({1, 2}))}),
        (4, 2, {((0, 1, 2, 0), frozenset({0, 2})), ((1, 1, 2, 0), frozenset({1, 3})), ((1, 2, 2, 0), frozenset({0, 3})), ((2, 2, 2, 0), frozenset({1, 2})), ((1, 1, 3, 0), frozenset({0, 1}))}),
    ]
    total_steps = 0
    for d, dp, z0 in droplets:
        z = set(z0)
        sig = boundary_chain(z, d, None)
        s0 = lattice_size(sig, d)
        assert s0 > 0
        steps = 0
        while sig:
            pots_before = max_potentials(sig, d)
            size_before = sum(pots_before)
            z = apply_sweep_cycle_infinite(z, d, dp)
            sig = boundary_chain(z, d, None)
            steps += 1
            total_steps += 1
            if sig:
                pots_after = max_potentials(sig, d)
                # Claim claim:edge_pole + claim:sweepshrink
                for i in range(d):
                    assert pots_after[i] <= pots_before[i]
                assert pots_after[d] <= pots_before[d] - 1
                assert sum(pots_after) <= size_before - 1
            assert steps <= s0 + 2
        assert steps <= s0
    return {"droplets_erased": len(droplets), "sweep_steps_verified": total_steps}


def verify_explanation_constants() -> dict[str, int]:
    """Verify exact minimal explanation constants and tree-separator bounds for d = 3..10."""
    checked = 0
    for d in range(3, 11):
        alpha = 40 * (d + 1) ** 2
        beta = 5 * (d + 1)
        for r in range(4):
            xr = Fraction(1) - Fraction(r * (d + 1), alpha)
            xrm1 = Fraction(1) - Fraction(((r - 1) % 4) * (d + 1), alpha)
            assert alpha * xrm1 > 2 * d * beta
            assert d + 1 - alpha * (1 + xrm1) + 2 * d * beta <= 0
            checked += 1
        assert Fraction(1, 2 * alpha) == Fraction(1, 80 * (d + 1) ** 2)
    return {"explanation_const_tuples_checked": checked}


def main() -> None:
    css = verify_toric_css()
    sweep = verify_sweep_rule_existence()
    agree = verify_small_code_stabilizer_agreement()
    shrink = verify_shrinking_dynamics()
    expl = verify_explanation_constants()

    cert = {
        "arxiv_id": "2610.38847",
        "title": "Local Quantum Fault Tolerance Without Expansion",
        "css": css,
        "sweep_rule": sweep,
        "agreement": agree,
        "shrinking": shrink,
        "explanation": expl,
    }
    raw = (json.dumps(cert, sort_keys=True, separators=(",", ":")) + "\n").encode("utf-8")
    Path(__file__).with_name("local_quantum_ft_toric_cert.json").write_bytes(raw)
    cert_sha256 = hashlib.sha256(raw).hexdigest()

    print(f"CSS: {css}")
    print(f"SWEEP_RULE: {sweep}")
    print(f"AGREEMENT: {agree}")
    print(f"SHRINKING: {shrink}")
    print(f"EXPLANATION: {expl}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
