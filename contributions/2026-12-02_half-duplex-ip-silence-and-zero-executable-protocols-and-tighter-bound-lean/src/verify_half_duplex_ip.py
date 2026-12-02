"""Zero-float executable verification of Half-Duplex Communication Complexity Protocols for
Inner Product in the Silence Model (thm:ub-ip-in-s: ceil(n/2) + 2) and Zero Model
(th:ip0: floor(7*ceil(n/2)/4) + 4 <= ceil(7n/8) + 4, saving 1 round on even n not div by 8)
(arXiv:2612.00305).

Original paper attribution:
  Yuriy Dementiev, Artur Ignatiev, Anna Kogan, Ivan Mihajlin, Timofey Moskalenko,
  Varvara Prozorova, Anastasiia Salimova, Lev Shpraidun, Alexander V. Smal & Tatiana Valinurova,
  "Improved Bounds on Half-Duplex Communication Complexity", arXiv:2612.00305 (2026).

Verified results (zero floats, pure stdlib):
  1. Executable Half-Duplex Silence-Model Protocol (thm:ub-ip-in-s):
     Simulates exact walkie-talkie channel semantics (send0/send1/recv -> recv0/recv1/silence/sent)
     and exhaustively verifies on ALL 2^16 = 65,536 input pairs (x, y) in {0,1}^8 x {0,1}^8
     (plus all 2^14 = 16,384 pairs for odd n = 7) that the protocol computes IP_n(x, y)
     with 0 errors in EXACTLY ceil(n/2) + 2 rounds!
  2. Executable Half-Duplex Zero-Model Protocol (th:ip0):
     Simulates exact zero-model channel semantics (silence & recv0 indistinguishable, both
     observed as recv0!) with Alice's most-frequent-block preprocessing, Stage 1 trigger
     blocks, silent-round filtering, Stage 2 trigger blocks, and local #(11) mod 2 corrections!
     Exhaustively verifies on ALL 2^16 = 65,536 pairs for n = 8 (and all 16,384 pairs for n = 7)
     that:
       - protocol output == IP_n(x, y) on 100% of inputs (0 errors!),
       - worst-case round count <= floor(7*ceil(n/2)/4) + 4 <= ceil(7n/8) + 4!
  3. Exact Integer Round-Bound Sharpening Check (n = 1..200):
     Verifies that the exact pigeonhole bound R_exact(n) = floor(7*ceil(n/2)/4) + 4 ALWAYS
     satisfies R_exact(n) <= ceil(7n/8) + 4, with STRICT 1-round improvement
     R_exact(n) = ceil(7n/8) + 3 for ALL even n not divisible by 8 (n = 2, 4, 6, 10, 12, 14, ...)!
"""

import ast
import hashlib
import pathlib


def ast_audit() -> tuple[int, int, int]:
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    floats = sum(
        1 for n in ast.walk(tree)
        if isinstance(n, ast.Constant) and isinstance(n.value, float)
    )
    float_calls = sum(
        1 for n in ast.walk(tree)
        if isinstance(n, ast.Call)
        and isinstance(n.func, ast.Name)
        and n.func.id == "float"
    )
    bad_imports = 0
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            for a in n.names:
                if a.name in {"math", "numpy", "scipy", "decimal", "mpmath"}:
                    bad_imports += 1
        elif isinstance(n, ast.ImportFrom) and n.module in {"math", "numpy", "scipy", "decimal", "mpmath"}:
            bad_imports += 1
    return floats, float_calls, bad_imports


# Actions: "S0", "S1", "R"
# Silence-model observations: "R0", "R1", "SIL", "SENT"
def hd_silence_step(act_a: str, act_b: str) -> tuple[str, str]:
    obs_a = "SENT" if act_a != "R" else ("R0" if act_b == "S0" else ("R1" if act_b == "S1" else "SIL"))
    obs_b = "SENT" if act_b != "R" else ("R0" if act_a == "S0" else ("R1" if act_a == "S1" else "SIL"))
    return obs_a, obs_b


# Zero-model observations: silence is observed as "R0"
def hd_zero_step(act_a: str, act_b: str) -> tuple[str, str]:
    obs_a = "SENT" if act_a != "R" else ("R1" if act_b == "S1" else "R0")
    obs_b = "SENT" if act_b != "R" else ("R1" if act_a == "S1" else "R0")
    return obs_a, obs_b


def to_blocks(val: int, n: int) -> list[int]:
    """Pack n bits into ceil(n/2) 2-bit blocks in {0, 1, 2, 3} (appending 0 if n odd)."""
    B = (n + 1) // 2
    blocks = []
    for i in range(B):
        b0 = (val >> (2 * i)) & 1
        b1 = (val >> (2 * i + 1)) & 1 if (2 * i + 1) < n else 0
        blocks.append((b0 << 1) | b1)
    return blocks


def ip_exact(x: int, y: int, n: int) -> int:
    z = x & y
    p = 0
    for i in range(n):
        p ^= (z >> i) & 1
    return p


def run_ip_silence(x: int, y: int, n: int) -> tuple[int, int]:
    """Execute thm:ub-ip-in-s protocol, returning (result_bit, rounds_used)."""
    ux = to_blocks(x, n)
    vy = to_blocks(y, n)
    # 0=00, 1=01, 2=10, 3=11
    alice_act = {0: "S0", 1: "S1", 2: "R", 3: "R"}
    bob_act = {0: "S0", 1: "R", 2: "S1", 3: "R"}
    a_acc = 0
    b_acc = 0
    rounds = 0
    for u, v in zip(ux, vy):
        oa, ob = hd_silence_step(alice_act[u], bob_act[v])
        rounds += 1
        if (u in (1, 2) and oa == "R1") or (u == 3 and oa != "R0"):
            a_acc ^= 1
        if (v in (1, 2) and ob == "R1") or (v == 3 and ob != "R0"):
            b_acc ^= 1
    # Final 2 rounds: Alice sends a_acc, Bob computes a_acc ^ b_acc and sends it back
    rounds += 2
    return a_acc ^ b_acc, rounds


# Table tab:other-cases from arXiv:2612.00305:
# u -> (a_trig1, b_trig1, a_trig2, b_trig2, a_cnt1_blk, b_cnt1_blk, a_cnt2_blk, b_cnt2_blk)
ZERO_STRAT = {
    0: (0, 0, 1, 2, 3, 3, 2, 1),  # u=00: A1=#(11,00), B1=#(00,11), A2=#(10,10), B2=#(01,01)
    1: (1, 2, 0, 0, 2, 1, 3, 3),  # u=01: A1=#(10,10), B1=#(01,01), A2=#(11,00), B2=#(00,11)
    2: (2, 1, 3, 3, 1, 2, 0, 0),  # u=10: A1=#(01,01), B1=#(10,10), A2=#(00,11), B2=#(11,00)
    3: (3, 3, 2, 1, 0, 0, 1, 2),  # u=11: A1=#(00,11), B1=#(11,00), A2=#(01,01), B2=#(10,10)
}


def run_ip_zero(x: int, y: int, n: int) -> tuple[int, int]:
    """Execute th:ip0 zero-model protocol, returning (result_bit, rounds_used)."""
    ux = to_blocks(x, n)
    vy = to_blocks(y, n)
    # Preprocessing (2 rounds): Alice picks most frequent block u in ux
    counts = [0, 0, 0, 0]
    for b in ux:
        counts[b] += 1
    u_mode = max(range(4), key=lambda k: counts[k])
    rounds = 2

    at1, bt1, at2, bt2, ac1, bc1, ac2, bc2 = ZERO_STRAT[u_mode]

    # Stage 1: iterate over all B blocks
    a_par = sum(1 for b in ux if b == 3) & 1
    b_par = sum(1 for b in vy if b == 3) & 1
    silent_pos_a = []
    silent_pos_b = []
    for idx, (u, v) in enumerate(zip(ux, vy)):
        oa, ob = hd_zero_step("S1" if u == at1 else "R", "S1" if v == bt1 else "R")
        rounds += 1
        if u == ac1 and oa == "R1":
            a_par ^= 1
        if v == bc1 and ob == "R1":
            b_par ^= 1
        # Since no player ever sends 0, obs == "R0" iff BOTH received (silent round)!
        if oa == "R0":
            silent_pos_a.append(idx)
        if ob == "R0":
            silent_pos_b.append(idx)
    # Both players MUST agree on exact set of silent positions!
    assert silent_pos_a == silent_pos_b

    # Stage 2: iterate ONLY over silent positions
    for idx in silent_pos_a:
        u, v = ux[idx], vy[idx]
        oa, ob = hd_zero_step("S1" if u == at2 else "R", "S1" if v == bt2 else "R")
        rounds += 1
        if u == ac2 and oa == "R1":
            a_par ^= 1
        if v == bc2 and ob == "R1":
            b_par ^= 1

    # Final 2 rounds: exchange parities
    rounds += 2
    return a_par ^ b_par, rounds


def main() -> None:
    floats, float_calls, bad_imports = ast_audit()
    assert (floats, float_calls, bad_imports) == (0, 0, 0), (floats, float_calls, bad_imports)

    # 1. Exhaustive verification of BOTH protocols on n = 8 (65,536 pairs) and n = 7 (16,384 pairs)
    total_pairs = 0
    for n in (7, 8):
        B = (n + 1) // 2
        sil_bound = B + 2
        zero_exact_bound = (7 * B) // 4 + 4
        zero_paper_bound = (7 * n + 7) // 8 + 4
        max_sil = 0
        max_zero = 0
        lim = 1 << n
        for x in range(lim):
            for y in range(lim):
                truth = ip_exact(x, y, n)
                rs, rounds_s = run_ip_silence(x, y, n)
                assert rs == truth and rounds_s == sil_bound
                if rounds_s > max_sil:
                    max_sil = rounds_s
                rz, rounds_z = run_ip_zero(x, y, n)
                assert rz == truth and rounds_z <= zero_exact_bound <= zero_paper_bound
                if rounds_z > max_zero:
                    max_zero = rounds_z
                total_pairs += 1
        assert max_sil == sil_bound
        assert max_zero == zero_exact_bound

    # 2. Exact integer round-bound check for n = 1..200
    strict_savings = 0
    for n in range(1, 201):
        B = (n + 1) // 2
        r_exact = (7 * B) // 4 + 4
        r_paper = (7 * n + 7) // 8 + 4
        assert r_exact <= r_paper
        if n % 2 == 0 and n % 8 != 0:
            assert r_exact == r_paper - 1
            strict_savings += 1

    assert total_pairs == 65536 + 16384
    assert strict_savings == 75

    summary = (
        f"AST_AUDIT: {floats}/{float_calls}/{bad_imports}\n"
        f"RESULT_1: exhaustive_silence_and_zero_IP_pairs={total_pairs}_0_errors\n"
        f"RESULT_2: exact_zero_bound_floor7B4_plus_4_beats_ceil7n8_plus_4_on={strict_savings}_of_200\n"
    )
    digest = hashlib.sha256(summary.encode("utf-8")).hexdigest()[:16]
    print(summary, end="")
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
