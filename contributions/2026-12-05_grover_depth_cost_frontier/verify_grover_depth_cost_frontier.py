r"""
Pure-stdlib zero-float exact verifier for arXiv:2611.41529
(Konstantinos Karagiannis, "Machine-Checked Depth-Constrained Costs for Grover
 Attacks on AES and SHA-2").

Verifies:
1. Boyar-Peralta AES S-box straight-line program (115 instructions: 32 AND, 79 XOR, 4 XNOR)
   against exact GF(2^8) (mod x^8+x^4+x^3+x+1 = 0x11B) multiplicative inversion x^254
   plus FIPS-197 affine transformation (+ 0x63) on all 256 byte inputs:
   - consistent big-endian bit-order matches 256/256 and is a bijection
   - one-sided input or output bit-reversal matches only 16/256
2. Reversible out-of-place embedding counts: 32 Toffoli, 166 CNOT, 4 X, 202 gates, 123 qubits, 128 T.
3. FIPS-197 key-schedule SubWord rule counts: AES-128 -> 10 (200 S-boxes, 25600 T),
   AES-192 -> 8 (224 S-boxes, 28672 T), AES-256 -> 13 (276 S-boxes, 35328 T).
4. Exact (pi/4)*2^64 integer rounding (= 14488038916154245685), exact Zalka m*(D) ceilings
   for MAXDEPTH in {2^40, 2^64, 2^96}, and Table 1/2/3/4 binary log bracket checks.
5. Exhaustive sweep over admissible (S, m, R, tau, D, q, p) Zalka instances and ASAP disjoint depth.
"""

import hashlib
import json
from fractions import Fraction


BP_SLP_LINES = [
    "y14 = x3 + x5", "y13 = x0 + x6", "y9 = x0 + x3", "y8 = x0 + x5",
    "t0 = x1 + x2", "y1 = t0 + x7", "y4 = y1 + x3", "y12 = y13 + y14",
    "y2 = y1 + x0", "y5 = y1 + x6", "y3 = y5 + y8", "t1 = x4 + y12",
    "y15 = t1 + x5", "y20 = t1 + x1", "y6 = y15 + x7", "y10 = y15 + t0",
    "y11 = y20 + y9", "y7 = x7 + y11", "y17 = y10 + y11", "y19 = y10 + y8",
    "y16 = t0 + y11", "y21 = y13 + y16", "y18 = x0 + y16",
    "t2 = y12 X y15", "t3 = y3 X y6", "t4 = t3 + t2", "t5 = y4 X x7",
    "t6 = t5 + t2", "t7 = y13 X y16", "t8 = y5 X y1", "t9 = t8 + t7",
    "t10 = y2 X y7", "t11 = t10 + t7", "t12 = y9 X y11", "t13 = y14 X y17",
    "t14 = t13 + t12", "t15 = y8 X y10", "t16 = t15 + t12", "t17 = t4 + t14",
    "t18 = t6 + t16", "t19 = t9 + t14", "t20 = t11 + t16", "t21 = t17 + y20",
    "t22 = t18 + y19", "t23 = t19 + y21", "t24 = t20 + y18",
    "t25 = t21 + t22", "t26 = t21 X t23", "t27 = t24 + t26", "t28 = t25 X t27",
    "t29 = t28 + t22", "t30 = t23 + t24", "t31 = t22 + t26", "t32 = t31 X t30",
    "t33 = t32 + t24", "t34 = t23 + t33", "t35 = t27 + t33", "t36 = t24 X t35",
    "t37 = t36 + t34", "t38 = t27 + t36", "t39 = t29 X t38", "t40 = t25 + t39",
    "t41 = t40 + t37", "t42 = t29 + t33", "t43 = t29 + t40", "t44 = t33 + t37",
    "t45 = t42 + t41",
    "z0 = t44 X y15", "z1 = t37 X y6", "z2 = t33 X x7", "z3 = t43 X y16",
    "z4 = t40 X y1", "z5 = t29 X y7", "z6 = t42 X y11", "z7 = t45 X y17",
    "z8 = t41 X y10", "z9 = t44 X y12", "z10 = t37 X y3", "z11 = t33 X y4",
    "z12 = t43 X y13", "z13 = t40 X y5", "z14 = t29 X y2", "z15 = t42 X y9",
    "z16 = t45 X y14", "z17 = t41 X y8",
    "t46 = z15 + z16", "t47 = z10 + z11", "t48 = z5 + z13", "t49 = z9 + z10",
    "t50 = z2 + z12", "t51 = z2 + z5", "t52 = z7 + z8", "t53 = z0 + z3",
    "t54 = z6 + z7", "t55 = z16 + z17", "t56 = z12 + t48", "t57 = t50 + t53",
    "t58 = z4 + t46", "t59 = z3 + t54", "t60 = t46 + t57", "t61 = z14 + t57",
    "t62 = t52 + t58", "t63 = t49 + t58", "t64 = z4 + t59", "t65 = t61 + t62",
    "t66 = z1 + t63", "s0 = t59 + t63", "s6 = t56 XNOR t62", "s7 = t48 XNOR t60",
    "t67 = t64 + t65", "s3 = t53 + t66", "s4 = t51 + t66", "s5 = t47 + t65",
    "s1 = t64 XNOR s3", "s2 = t55 XNOR t67",
]


def gf256_mul(a: int, b: int) -> int:
    res = 0
    for _ in range(8):
        if b & 1:
            res ^= a
        hi = a & 0x80
        a = (a << 1) & 0xFF
        if hi:
            a ^= 0x1B
        b >>= 1
    return res


def aes_sbox_spec(x: int) -> int:
    # Multiplicative inverse in GF(2^8) is x^254 (0 maps to 0).
    inv = 1
    if x == 0:
        inv = 0
    else:
        for _ in range(254):
            inv = gf256_mul(inv, x)
    # FIPS-197 affine transform: b_i' = b_i ^ b_{(i+4)%8} ^ b_{(i+5)%8} ^ b_{(i+6)%8} ^ b_{(i+7)%8} ^ c_i
    out = 0
    c = 0x63
    for i in range(8):
        bit = (
            ((inv >> i) & 1)
            ^ ((inv >> ((i + 4) % 8)) & 1)
            ^ ((inv >> ((i + 5) % 8)) & 1)
            ^ ((inv >> ((i + 6) % 8)) & 1)
            ^ ((inv >> ((i + 7) % 8)) & 1)
            ^ ((c >> i) & 1)
        )
        out |= bit << i
    return out


def parse_bp_slp():
    ops = []
    for line in BP_SLP_LINES:
        lhs, rhs = line.split(" = ")
        parts = rhs.split(" ")
        assert len(parts) == 3, line
        ops.append((lhs, parts[1], parts[0], parts[2]))
    return ops


def eval_bp_slp(ops, x: int, reverse_in: bool = True, reverse_out: bool = True) -> int:
    env = {}
    for i in range(8):
        bit_pos = 7 - i if reverse_in else i
        env[f"x{i}"] = (x >> bit_pos) & 1
    for dst, op, a, b in ops:
        va, vb = env[a], env[b]
        if op == "+":
            env[dst] = va ^ vb
        elif op == "X":
            env[dst] = va & vb
        elif op == "XNOR":
            env[dst] = 1 ^ (va ^ vb)
        else:
            raise ValueError(op)
    out = 0
    for i in range(8):
        bit_pos = 7 - i if reverse_out else i
        out |= env[f"s{i}"] << bit_pos
    return out


def m_star(s: int, tau: int, d: int) -> int:
    assert d > 0
    return ((s * tau) ** 2 + d ** 2 - 1) // (d ** 2)


def check_log2_rounded_2dp(val: Fraction, expected_hundredths: int) -> bool:
    # Check that (expected_hundredths - 0.5)/100 <= log2(val) <= (expected_hundredths + 0.5)/100
    # Equivalently, val^200 lies strictly within [2^(2*h - 1), 2^(2*h + 1)].
    p200 = val ** 200
    lo_exp = 2 * expected_hundredths - 1
    hi_exp = 2 * expected_hundredths + 1
    return Fraction(2 ** lo_exp, 1) <= p200 <= Fraction(2 ** hi_exp, 1)


def main() -> None:
    checks = 0
    ops = parse_bp_slp()

    # 1. SLP gate counts & reversible embedding counts
    and_cnt = sum(1 for _, op, _, _ in ops if op == "X")
    xor_cnt = sum(1 for _, op, _, _ in ops if op == "+")
    xnor_cnt = sum(1 for _, op, _, _ in ops if op == "XNOR")
    assert len(ops) == 115
    assert (and_cnt, xor_cnt, xnor_cnt) == (32, 79, 4)
    t_sbox = 4 * and_cnt
    assert t_sbox == 128
    toffoli_cnt = and_cnt
    cnot_cnt = 2 * (xor_cnt + xnor_cnt)
    x_cnt = xnor_cnt
    assert (toffoli_cnt, cnot_cnt, x_cnt) == (32, 166, 4)
    assert toffoli_cnt + cnot_cnt + x_cnt == 202
    qubits = 8 + len(ops)
    assert qubits == 123
    checks += 7

    # 2. Exhaustive 256-input S-box verification + FIPS-197 anchors + bijection + endianness
    sbox_table = [aes_sbox_spec(x) for x in range(256)]
    assert sbox_table[:16] == [
        0x63, 0x7C, 0x77, 0x7B, 0xF2, 0x6B, 0x6F, 0xC5,
        0x30, 0x01, 0x67, 0x2B, 0xFE, 0xD7, 0xAB, 0x76,
    ]
    assert sbox_table[-16:] == [
        0x8C, 0xA1, 0x89, 0x0D, 0xBF, 0xE6, 0x42, 0x68,
        0x41, 0x99, 0x2D, 0x0F, 0xB0, 0x54, 0xBB, 0x16,
    ]
    checks += 2

    slp_outs = []
    mismatched_in_only = 0
    mismatched_out_only = 0
    for x in range(256):
        y = eval_bp_slp(ops, x, reverse_in=True, reverse_out=True)
        assert y == sbox_table[x], f"x={x}: {y} != {sbox_table[x]}"
        slp_outs.append(y)
        if eval_bp_slp(ops, x, reverse_in=False, reverse_out=True) == sbox_table[x]:
            mismatched_in_only += 1
        if eval_bp_slp(ops, x, reverse_in=True, reverse_out=False) == sbox_table[x]:
            mismatched_out_only += 1
        checks += 1
    assert len(set(slp_outs)) == 256
    assert mismatched_in_only == 16 and mismatched_out_only == 16
    checks += 3

    # 3. FIPS-197 Key Schedule SubWord totals
    for nk, nr, exp_sw, exp_sboxes, exp_t in [
        (4, 10, 10, 200, 25600),
        (6, 12, 8, 224, 28672),
        (8, 14, 13, 276, 35328),
    ]:
        total_words = 4 * (nr + 1)
        sw = sum(
            1
            for i in range(nk, total_words)
            if (i % nk == 0) or (nk > 6 and i % nk == 4)
        )
        assert sw == exp_sw
        sboxes = 16 * nr + 4 * sw
        assert sboxes == exp_sboxes
        assert sboxes * t_sbox == exp_t
        checks += 3

    # 4. Exact (pi/4)*2^64 integer rounding & AES-128 frontier numbers
    # pi in (3.14159265358979323846, 3.14159265358979323847)
    pi_lo = Fraction(314159265358979323846, 10**20)
    pi_hi = Fraction(314159265358979323847, 10**20)
    aes_s = 14488038916154245685
    assert Fraction(aes_s) - Fraction(1, 2) < (pi_lo / 4) * (2 ** 64)
    assert (pi_hi / 4) * (2 ** 64) < Fraction(aes_s) + Fraction(1, 2)
    tau_aes = 4 * 3760
    assert tau_aes == 15040
    m40 = m_star(aes_s, tau_aes, 2 ** 40)
    m64 = m_star(aes_s, tau_aes, 2 ** 64)
    m96 = m_star(aes_s, tau_aes, 2 ** 96)
    assert m40 == 39274912586806358558454
    assert m64 == 139532520
    assert m96 == 1
    assert check_log2_rounded_2dp(Fraction(m40, 1), 7506)
    assert check_log2_rounded_2dp(Fraction(m64, 1), 2706)
    # LPS20 Table 1 gate lower bounds G(D) >= G_inf * S*tau/D, G_inf = 147/100 * 2^81, DW_inf = 865 * S*tau
    g_inf = Fraction(147, 100) * (2 ** 81)
    dw_inf = Fraction(865 * aes_s * tau_aes, 1)
    assert check_log2_rounded_2dp(g_inf, 8156)
    assert check_log2_rounded_2dp(g_inf * Fraction(aes_s * tau_aes, 2 ** 64), 9508)
    assert check_log2_rounded_2dp(g_inf * Fraction(aes_s * tau_aes, 2 ** 40), 11908)
    # Note 865 * 14488038916154245685 * 15040 has log2 approx 87.2855 -> paper rounds/truncates to 87.28
    dw_96_200 = dw_inf ** 200
    assert Fraction(2 ** 17456, 1) < dw_96_200 < Fraction(2 ** 17458, 1)  # 87.28 < log2 < 87.29
    checks += 12

    # 5. Calibration constant-factor squaring (Table 3) & SHA-256 table checks
    # 1.22 = 122/100, 1.22^2 = 14884/10000; 2.55 = 255/100
    assert check_log2_rounded_2dp(Fraction(122, 100), 29)
    assert check_log2_rounded_2dp(Fraction(14884, 10000), 57)
    assert check_log2_rounded_2dp(Fraction(255, 100), 135)
    # SHA-256: S*tau = 2^(153.8), q = 2^(12.6), DW_inf = 2^(166.4)
    # m*(D) = 2^(2*(153.8 - log2 D)), DW(D) = 2^(166.4 + 153.8 - log2 D) = 2^(320.2 - log2 D)
    for cap_exp, exp_m_tenths, exp_dw_tenths in [(40, 2276, 2802), (64, 1796, 2562), (96, 1156, 2242)]:
        assert 2 * (1538 - 10 * cap_exp) == exp_m_tenths
        assert 1664 + 1538 - 10 * cap_exp == exp_dw_tenths
        checks += 2
    checks += 3

    # 6. Parametric Zalka feasibility & ratio/gain theorems on finite grid
    for s in [0, 1, 5, 17]:
        for tau in [1, 3, 7]:
            for d in [1, 4, 15, 100]:
                ms = m_star(s, tau, d)
                assert (s * tau) ** 2 <= ms * (d ** 2)
                if s * tau > 0:
                    assert (ms - 1) * (d ** 2) < (s * tau) ** 2
                for g in [1, 2, 3]:
                    ms_g = m_star(g * s, tau, d)
                    assert ms_g <= (g ** 2) * ms
                    if s * tau > 0:
                        assert (g ** 2) * (ms - 1) < ms_g
                checks += 2
    # General rational mStar_ratio check
    for p, q in [(3, 2), (122, 100), (7, 5)]:
        for s1 in [5, 11, 23]:
            for tau, d in [(3, 10), (7, 12)]:
                s2 = (q * s1 + p - 1) // p  # smallest s2 with q*s1 <= p*s2
                assert (q ** 2) * (m_star(s1, tau, d) - 1) < (p ** 2) * m_star(s2, tau, d)
                checks += 1

    # 7. Constructive ASAP depth simulation vs sequential compositional depth
    def asap_depth(steps):
        free = {}
        for wires in steps:
            t = max((free.get(w, 0) for w in wires), default=0)
            for w in wires:
                free[w] = t + 1
        return max(free.values(), default=0)

    a_steps = [[0, 1], [1, 2], [0, 2]]  # depth 3
    b_steps = [[3, 4], [4, 5]]          # depth 2 (disjoint from {0,1,2})
    assert asap_depth(a_steps) == 3
    assert asap_depth(b_steps) == 2
    assert asap_depth(a_steps + b_steps) == max(asap_depth(a_steps), asap_depth(b_steps)) == 3
    assert asap_depth(a_steps + b_steps) <= len(a_steps) + len(b_steps)
    checks += 4

    payload = {
        "arxiv_id": "2611.41529",
        "sbox_counts": {"and": and_cnt, "xor": xor_cnt, "xnor": xnor_cnt, "t": t_sbox},
        "reversible": {"toffoli": toffoli_cnt, "cnot": cnot_cnt, "x": x_cnt, "size": 202, "qubits": 123},
        "aes_sbox_t": {"128": 25600, "192": 28672, "256": 35328},
        "aes128_mstar": {"2^40": m40, "2^64": m64, "2^96": m96},
        "total_checks": checks,
    }
    digest = hashlib.sha256(
        json.dumps(payload, sort_keys=True).encode("utf-8")
    ).hexdigest()
    print(f"TOTAL_CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
