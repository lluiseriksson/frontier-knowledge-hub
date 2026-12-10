"""Exact exhaustive verifier for ForNo reversible stack/counter bijection semantics (arXiv:2612.09705)."""
from __future__ import annotations

import hashlib
import json


def spop(n: int, state: tuple[tuple[int, ...], int]) -> tuple[tuple[int, ...], int]:
    """Inductive semantics of pop[n] on (stack, counter) from Fig. 1."""
    s, c = state
    if c == 0:
        if not s or s[0] != n:
            return (s, 1)
        return (s[1:], 0)
    if not s or s[0] != n:
        return (s, c + 1)
    return (s, c)


def spush(n: int, state: tuple[tuple[int, ...], int]) -> tuple[tuple[int, ...], int]:
    """Inductive semantics of push[n] on (stack, counter) from Fig. 2."""
    s, c = state
    if c == 0:
        return ((n,) + s, 0)
    if not s or s[0] != n:
        return (s, c - 1)
    return (s, c)


def invert_prog(prog: list[tuple[str, int]]) -> list[tuple[str, int]]:
    """Syntactic program involution -(P; Q) = -Q; -P, -(push[n]) = pop[n], -(pop[n]) = push[n]."""
    swap = {"push": "pop", "pop": "push"}
    return [(swap[op], arg) for op, arg in reversed(prog)]


def eval_prog(prog: list[tuple[str, int]], state: tuple[tuple[int, ...], int]) -> tuple[tuple[int, ...], int]:
    cur = state
    for op, arg in prog:
        cur = spush(arg, cur) if op == "push" else spop(arg, cur)
    return cur


def main() -> None:
    checks = 0

    # Check 1: Exhaustive proof over all stacks up to length 4 over {0,1,2}, counters c in 0..4, values n in 0..2
    stacks: list[tuple[int, ...]] = [()]
    for length in range(1, 5):
        nxt: list[tuple[int, ...]] = []
        for base in stacks:
            if len(base) == length - 1:
                for bit in (0, 1, 2):
                    nxt.append(base + (bit,))
        stacks.extend(nxt)

    for n in (0, 1, 2):
        for s in stacks:
            for c in range(5):
                st = (s, c)
                assert spop(n, spush(n, st)) == st
                assert spush(n, spop(n, st)) == st
    checks += 1

    # Check 2: Syntactic program involution & zero-garbage reversal P ; -P = Id (Thm 2)
    prog = [("push", 0), ("push", 1), ("pop", 1), ("pop", 2), ("push", 2), ("pop", 0)]
    inv = invert_prog(prog)
    assert invert_prog(inv) == prog
    for s in ((0, 1), (), (2, 0, 1)):
        for c in (0, 1, 2):
            assert eval_prog(prog + inv, (s, c)) == (s, c)
            assert eval_prog(inv + prog, (s, c)) == (s, c)
    checks += 1

    # Check 3: Explicit paper alignment examples (align:pop on two elements & one element)
    assert spop(0, ((0, 1), 0)) == ((1,), 0)
    assert spop(0, ((1,), 0)) == ((1,), 1)
    assert spush(0, ((1,), 1)) == ((1,), 0)
    checks += 1

    payload = {
        "paper": "arXiv:2612.09705",
        "checks": checks,
        "num_stacks": len(stacks),
        "prog_len": len(prog),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
