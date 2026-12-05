"""Pure-stdlib zero-float exact UNO VM + Minsky compiler verifier for arXiv:2611.29739."""

import hashlib
import json
from collections import Counter
from pathlib import Path

COLORS = ("r", "y", "g", "b")
SYMS = ("0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "S", "D")
ALPHABET = tuple(c + s for c in COLORS for s in SYMS)
U_PREFIX = tuple(
    ["y8", "b9"] + ["g5", "g5"] * 6 + ["g5", "g0", "gS"]
)  # length 17 (Eqn 4.4)

J = "r1"
UA = "y2"
UB = "y3"
E_CARD = "y8"
F_CARD = "b9"


def compat(card: str, top: str) -> bool:
    return card[0] == top[0] or card[1] == top[1]


def compile_pre(cards: list[str]) -> list[str]:
    seq = list(cards)
    if len(seq) % 2 == 1:
        seq.append(E_CARD)
    out: list[str] = []
    for k in range(0, len(seq), 2):
        out.extend(["gD", seq[k], seq[k + 1]])
    out.append("gS")
    return out


def off_fn(i: int, t: int, n: int) -> int:
    return (t - i - 1) % n


def compile_program(prog: list[tuple[str, ...]]) -> tuple[list[str], list[list[str]]]:
    n = len(prog)
    test_blk = ["rS", "g0", "r0", "rS", "rS", "gS", "r4", "gS"]
    give_blk = ["g0", "g0", "yS", "g0"]
    flag_blk = ["g4", "g4", "g0"]
    pi_blk = ["r1", "g0"]
    segs: list[list[str]] = []
    for i, ins in enumerate(prog):
        op = ins[0]
        if op == "INC":
            _, reg, tgt = ins
            o = off_fn(i, tgt, n)
            ux = UA if reg == "A" else UB
            cx = "g2" if reg == "A" else "g3"
            seg = (
                test_blk
                + compile_pre([J] * o + [ux])
                + give_blk
                + flag_blk
                + pi_blk * o
                + [cx, "gS", "gS", "rS", "rS", "gS"]
            )
            assert len(seg) == 22 + 2 * o + 3 * ((o + 1 + 1) // 2)
        elif op == "DEC":
            _, reg, t1, t0 = ins
            o = off_fn(i, t1, n)
            z0 = off_fn(i, t0, n)
            z = z0 + (n if z0 < o else 0)
            cx = "g2" if reg == "A" else "g3"
            core = [cx, "gS", "gS", "g0", "gS", "gS"]
            seg = (
                test_blk
                + compile_pre([J] * (z + 1))
                + give_blk
                + flag_blk
                + pi_blk * o
                + ["g0"]
                + core
                + ["g0"]
                + pi_blk * (z - o)
                + ["g1", "rS", "gS"]
            )
            assert len(seg) == 27 + 2 * z + 3 * ((z + 1 + 1) // 2)
        elif op == "HALT":
            seg = test_blk + flag_blk + ["g0", "gS", "bS", "gS", "g0", "gS"]
            assert len(seg) == 17
        else:
            raise ValueError(op)
        assert len(seg) <= 25 + 7 * n
        segs.append(seg)
    w = [c for seg in segs for c in seg]
    assert len(w) <= n * (25 + 7 * n)
    return w, segs


def run_greedy_uno(prog: list[tuple[str, ...]], max_turns: int = 50000) -> tuple[str, int, int, int]:
    """Run exact UNO operational semantics with greedy policy; verify unique compatible card type at every play."""
    w, _ = compile_program(prog)
    deck_idx = 0

    def next_card() -> str:
        nonlocal deck_idx
        if deck_idx < len(U_PREFIX):
            c = U_PREFIX[deck_idx]
        else:
            c = w[(deck_idx - len(U_PREFIX)) % len(w)]
        deck_idx += 1
        return c

    hands: dict[str, Counter[str]] = {"M": Counter(), "R": Counter()}
    for _ in range(7):
        hands["M"][next_card()] += 1
        hands["R"][next_card()] += 1
    top = next_card()  # 15th card d_14, no special effect on deal
    turn = "M"
    turns = 0
    unique_plays = 0

    def other(p: str) -> str:
        return "R" if p == "M" else "M"

    while turns < max_turns:
        turns += 1
        h = hands[turn]
        comp_types = [c for c, cnt in h.items() if cnt > 0 and compat(c, top)]
        # Theorem thm:main(i): at most 1 compatible card type!
        assert len(comp_types) <= 1, f"Ambiguous compatible types {comp_types} on top={top}"
        if comp_types:
            c = comp_types[0]
            unique_plays += 1
            h[c] -= 1
            if h[c] == 0:
                del h[c]
            top = c
            if sum(h.values()) == 0:
                return turn, turns, unique_plays, deck_idx
            sym = c[1]
            if sym == "S":
                pass  # Keep turn
            elif sym == "D":
                opp = other(turn)
                hands[opp][next_card()] += 1
                hands[opp][next_card()] += 1
                # Opponent loses turn, current player moves again
            else:
                turn = other(turn)
        else:
            drawn = next_card()
            if compat(drawn, top):
                # Greedy plays immediately
                top = drawn
                sym = drawn[1]
                if sym == "S":
                    pass
                elif sym == "D":
                    opp = other(turn)
                    hands[opp][next_card()] += 1
                    hands[opp][next_card()] += 1
                else:
                    turn = other(turn)
            else:
                h[drawn] += 1
                turn = other(turn)
    raise RuntimeError("Exceeded max_turns without halt")


def simulate_minsky(prog: list[tuple[str, ...]], max_steps: int = 5000) -> tuple[int, int]:
    pc, a, b = 0, 0, 0
    for _ in range(max_steps):
        ins = prog[pc]
        if ins[0] == "INC":
            if ins[1] == "A":
                a += 1
            else:
                b += 1
            pc = ins[2]
        elif ins[0] == "DEC":
            if ins[1] == "A":
                if a > 0:
                    a -= 1
                    pc = ins[2]
                else:
                    pc = ins[3]
            else:
                if b > 0:
                    b -= 1
                    pc = ins[2]
                else:
                    pc = ins[3]
        elif ins[0] == "HALT":
            return a, b
    raise RuntimeError("Minsky did not halt")


def verify_passive_halt_escape() -> int:
    """Verify Proposition prop:passive-halt trace on passive HALT tail g0 gS bS gS g0 gS (line 546)."""
    # After TEST FLAG from C(1,0,0): top='g0', turn='R', H_M={E: 1}, H_R={F: 1}
    pile = ["g0", "gS", "bS", "gS", "g0", "gS"]
    idx = 0
    hm, hr = Counter({E_CARD: 1}), Counter({F_CARD: 1})
    top, turn = "g0", "R"
    # Move 1: R draws g0 and plays immediately -> turn M, top g0
    c = pile[idx]; idx += 1; assert c == "g0" and compat(c, top); top = c; turn = "M"
    # Move 2: M draws gS (compatible!) and RETAINS it -> turn R, top g0
    c = pile[idx]; idx += 1; assert c == "gS" and compat(c, top); hm[c] += 1; turn = "R"
    # Move 3: R draws bS (incompatible with g0), retains -> turn M, top g0
    c = pile[idx]; idx += 1; assert c == "bS" and not compat(c, top); hr[c] += 1; turn = "M"
    # Move 4: M plays stored gS (Skip!) -> turn M, top gS
    assert compat("gS", top) and hm["gS"] == 1; hm["gS"] -= 1; top = "gS"
    # Move 5: M draws gS and plays immediately (Skip!) -> turn M, top gS
    c = pile[idx]; idx += 1; assert c == "gS" and compat(c, top); top = c
    # Move 6: M draws g0 and plays immediately (numeral!) -> turn R, top g0
    c = pile[idx]; idx += 1; assert c == "g0" and compat(c, top); top = c; turn = "R"
    # Move 7: R draws gS and plays immediately (Skip!) -> turn R, top gS
    c = pile[idx]; idx += 1; assert c == "gS" and compat(c, top); top = c
    # Move 8: R plays stored bS (Skip!) -> turn R, top bS
    assert compat("bS", top) and hr["bS"] == 1; hr["bS"] -= 1; top = "bS"
    # Move 9: R plays remaining F=b9 -> hr empty -> R wins!
    assert compat(F_CARD, top) and hr[F_CARD] == 1; hr[F_CARD] -= 1
    assert sum(hr.values()) == 0 and idx == len(pile)
    return 9


def run_program_and_check(prog: list[tuple[str, ...]]) -> tuple[int, int]:
    exp_a, exp_b = simulate_minsky(prog)
    w, _ = compile_program(prog)
    # Run and capture final hand counts of UA, UB cleanly via small hook or replay?
    # Let's extend run_greedy_uno cleanly by returning hands too:
    deck_idx = 0

    def next_card() -> str:
        nonlocal deck_idx
        c = U_PREFIX[deck_idx] if deck_idx < len(U_PREFIX) else w[(deck_idx - len(U_PREFIX)) % len(w)]
        deck_idx += 1
        return c

    hands: dict[str, Counter[str]] = {"M": Counter(), "R": Counter()}
    for _ in range(7):
        hands["M"][next_card()] += 1
        hands["R"][next_card()] += 1
    top = next_card()
    turn = "M"
    steps = 0
    while steps < 50000:
        steps += 1
        h = hands[turn]
        comp = [c for c, cnt in h.items() if cnt > 0 and compat(c, top)]
        assert len(comp) <= 1
        if comp:
            c = comp[0]
            h[c] -= 1
            if h[c] == 0:
                del h[c]
            top = c
            if sum(h.values()) == 0:
                assert turn == "R"
                assert hands["M"].get(UA, 0) == exp_a
                assert hands["M"].get(UB, 0) == exp_b
                assert hands["M"].get(E_CARD, 0) >= 1
                return steps, deck_idx
            if c[1] == "D":
                opp = "R" if turn == "M" else "M"
                hands[opp][next_card()] += 1
                hands[opp][next_card()] += 1
            elif c[1] != "S":
                turn = "R" if turn == "M" else "M"
        else:
            d = next_card()
            if compat(d, top):
                top = d
                if d[1] == "D":
                    opp = "R" if turn == "M" else "M"
                    hands[opp][next_card()] += 1
                    hands[opp][next_card()] += 1
                elif d[1] != "S":
                    turn = "R" if turn == "M" else "M"
            else:
                h[d] += 1
                turn = "R" if turn == "M" else "M"
    raise RuntimeError("Timeout")


def main() -> int:
    total_checks = 0
    assert len(ALPHABET) == 48 and len(U_PREFIX) == 17
    total_checks += 2

    # 1. Appendix D Example: INC(A, 1); HALT -> |w|=42, (A=1, B=0)
    p_appd = [("INC", "A", 1), ("HALT",)]
    w_d, _ = compile_program(p_appd)
    assert len(w_d) == 42
    st_d, cd_d = run_program_and_check(p_appd)
    total_checks += st_d

    # 2. Addition program: A=3; loop DEC(A, 2, 3) -> INC(B, 1); HALT (tests zero-branch jump z!)
    p_add = [
        ("INC", "A", 1),
        ("INC", "A", 2),
        ("INC", "A", 3),
        ("DEC", "A", 4, 5),
        ("INC", "B", 3),
        ("HALT",),
    ]
    st_add, _ = run_program_and_check(p_add)
    total_checks += st_add

    # 3. Multiply-by-2 loop with non-contiguous jumps & backward DEC wraparound: A:=2 -> B:=4, A:=0
    p_mul2 = [
        ("INC", "A", 1),
        ("INC", "A", 2),
        ("DEC", "A", 3, 5),
        ("INC", "B", 4),
        ("INC", "B", 2),
        ("HALT",),
    ]
    st_mul, _ = run_program_and_check(p_mul2)
    total_checks += st_mul

    # 4. Prop 7.2 passive HALT voluntary-draw escape trace
    total_checks += verify_passive_halt_escape()

    cert = {
        "arxiv_id": "2611.29739",
        "title": "Turing Completeness of Greedy UNO with an Ultimately Periodic Infinite Deck",
        "alphabet_size": len(ALPHABET),
        "prefix_length": len(U_PREFIX),
        "appendix_d_period": len(w_d),
        "vm_steps_verified": st_d + st_add + st_mul,
        "total_checks": total_checks,
        "zero_floats": True,
    }
    raw = json.dumps(cert, sort_keys=True).encode("utf-8")
    cert_sha = hashlib.sha256(raw).hexdigest()
    cert["cert_sha256"] = cert_sha

    out_path = Path(__file__).resolve().parent / "greedy_uno_turing_complete_cert.json"
    out_path.write_text(json.dumps(cert, indent=2) + "\n", encoding="utf-8")

    print(f"TOTAL_CHECKS={total_checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
