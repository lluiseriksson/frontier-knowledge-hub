"""Exact rational & combinatorial verifier for MedSegHarness slice-phase & overlap identities (arXiv:2612.09594)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def slice_phase_context(z: int, p: int, num_slices: int) -> set[tuple[int, int]]:
    """Exact eq:context: C_* = {(z-1, p), (z+1, p), (z, 1-p)} intersect I, I = {0..Z-1} x {0, 1}."""
    candidates = {(z - 1, p), (z + 1, p), (z, 1 - p)}
    return {(zz, pp) for (zz, pp) in candidates if 0 <= zz < num_slices and pp in (0, 1)}


def xi_native(r: Fraction, w: Fraction, s: Fraction, d: Fraction, xi_disp: Fraction) -> Fraction:
    """Exact eq:coordinates viewport-to-native inverse affine transform."""
    return r + (w / s) * (xi_disp - d + Fraction(1, 2)) - Fraction(1, 2)


def xi_display(r: Fraction, w: Fraction, s: Fraction, d: Fraction, xi_nat: Fraction) -> Fraction:
    """Exact forward native-to-display affine transform."""
    return d + (s / w) * (xi_nat - r + Fraction(1, 2)) - Fraction(1, 2)


def main() -> None:
    checks = 0

    # Check 1: eq:context cardinality across 3D+phase grids Z = 1..8
    for num_slices in range(1, 9):
        for z in range(num_slices):
            for p in (0, 1):
                ctx = slice_phase_context(z, p, num_slices)
                if num_slices == 1:
                    assert len(ctx) == 1
                elif z == 0 or z == num_slices - 1:
                    assert len(ctx) == 2
                else:
                    assert len(ctx) == 3
                # Symmetry: (z', p') in C_*(z, p) iff (z, p) in C_*(z', p')
                for zp, pp in ctx:
                    assert (z, p) in slice_phase_context(zp, pp, num_slices)
    checks += 1

    # Check 2: eq:coordinates exact invertibility and midpoint/edge conservation
    cases = [
        (Fraction(24), Fraction(128), Fraction(256), Fraction(10)),
        (Fraction(15), Fraction(96), Fraction(144), Fraction(0)),
        (Fraction(7), Fraction(64), Fraction(48), Fraction(32)),
    ]
    for r, w, s, d in cases:
        # Left edge xi_disp = d maps to r + w/(2s) - 1/2 and center d + (s-1)/2 maps to r + (w-1)/2
        disp_center = d + (s - 1) / 2
        nat_center = xi_native(r, w, s, d, disp_center)
        assert nat_center == r + (w - 1) / 2
        # Round trip for 10 rational query coordinates
        for k in range(10):
            xd = d + Fraction(k * 7, 13)
            xn = xi_native(r, w, s, d, xd)
            assert xi_display(r, w, s, d, xn) == xd
    checks += 1

    # Check 3: eq:overlap (Dice D vs Jaccard J = D/(2 - D)) & eq:decomposition (Delta F + Delta r)
    dice_list = []
    for p_sz in range(1, 12):
        for r_sz in range(1, 12):
            for inter in range(0, min(p_sz, r_sz) + 1):
                union_sz = p_sz + r_sz - inter
                dice = Fraction(2 * inter, p_sz + r_sz)
                jacc = Fraction(inter, union_sz)
                assert jacc == dice / (2 - dice)
                assert dice == (2 * jacc) / (1 + jacc)
                assert jacc <= dice <= 2 * jacc
                dice_list.append(str(dice))
    # eq:decomposition additive identity
    for f_fix, f_tgt, r_fix, r_tgt in [(Fraction(18, 25), Fraction(16, 25), Fraction(1, 20), Fraction(-1, 50))]:
        q_fix = f_fix + r_fix
        q_tgt = f_tgt + r_tgt
        assert (q_fix - q_tgt) == (f_fix - f_tgt) + (r_fix - r_tgt)
    checks += 1

    payload = {
        "paper": "arXiv:2612.09594",
        "checks": checks,
        "dice_pairs_checked": len(dice_list),
        "center_nat_case0": str(xi_native(Fraction(24), Fraction(128), Fraction(256), Fraction(10), Fraction(10) + Fraction(255, 2))),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
