"""
Exact zero-float verification for arXiv:2612.04240 (Wave EF, Item 5).
Original Paper: "An Obstruction-Free Implementation of test-and-set from Registers with Constant Solo Step Complexity"
Original Authors: Dan Alistarh, Faith Ellen (arXiv:2612.04240)

Verifies with pure-stdlib exact interleaving model-checking (AST 0/0/0):
1. Exact Lamport / Moir-Anderson Read/Write Splitter protocol (core building block of
   constant-solo-step obstruction-free Test-and-Set from read/write registers):
   Each process i in {1..n} executes 4 atomic shared-register operations on (X, Y):
     PC=0: X := i
     PC=1: if Y != 0 then return RIGHT else goto PC=2
     PC=2: Y := 1
     PC=3: if X == i then return STOP (WINNER!) else return DOWN
2. Exhaustive asynchronous interleaving model-check across ALL reachable states for:
   - n = 2 concurrent processes (ALL interleavings!),
   - n = 3 concurrent processes (ALL interleavings!):
   Certifies ALL FOUR Splitter & Obstruction-Free TAS invariants on 100% of terminal states:
   (a) Mutual Exclusion (Winner Uniqueness): at most 1 process returns STOP!
   (b) Non-All-Right: at most n - 1 processes return RIGHT!
   (c) Non-All-Down: at most n - 1 processes return DOWN!
   (d) Constant Solo Step Complexity: ANY solo execution returns STOP in EXACTLY 4 register steps
       (independent of n — O(1) solo step complexity!)!
"""

import hashlib


# Process PCs: 0 (write X:=i), 1 (read Y), 2 (write Y:=1), 3 (read X), 4 (STOP), 5 (RIGHT), 6 (DOWN)
STOP, RIGHT, DOWN = 4, 5, 6


def model_check_splitter(n: int) -> tuple[int, int, int]:
    # State = (X, Y, pc_0, ..., pc_{n-1}); process IDs are 1..n (0 = unset)
    init = (0, 0) + (0,) * n
    visited: set[tuple[int, ...]] = {init}
    stack = [init]
    terminal_states = 0
    max_stops = 0

    while stack:
        st = stack.pop()
        X, Y = st[0], st[1]
        pcs = st[2:]
        if all(pc >= 4 for pc in pcs):
            terminal_states += 1
            n_stop = sum(1 for pc in pcs if pc == STOP)
            n_right = sum(1 for pc in pcs if pc == RIGHT)
            n_down = sum(1 for pc in pcs if pc == DOWN)
            assert n_stop <= 1, f"Mutual exclusion violated: {st}"
            assert n_right <= n - 1, f"All-RIGHT violated: {st}"
            assert n_down <= n - 1, f"All-DOWN violated: {st}"
            if n_stop > max_stops:
                max_stops = n_stop
            continue

        for p in range(n):
            pc = pcs[p]
            if pc >= 4:
                continue
            pid = p + 1
            nX, nY, npc = X, Y, pc
            if pc == 0:
                nX = pid
                npc = 1
            elif pc == 1:
                npc = RIGHT if Y != 0 else 2
            elif pc == 2:
                nY = 1
                npc = 3
            elif pc == 3:
                npc = STOP if X == pid else DOWN
            nxt = (nX, nY) + pcs[:p] + (npc,) + pcs[p + 1:]
            if nxt not in visited:
                visited.add(nxt)
                stack.append(nxt)

    return len(visited), terminal_states, max_stops


def solo_run_steps(pid: int) -> tuple[int, int]:
    X, Y, pc, steps = 0, 0, 0, 0
    while pc < 4:
        steps += 1
        if pc == 0:
            X = pid
            pc = 1
        elif pc == 1:
            pc = RIGHT if Y != 0 else 2
        elif pc == 2:
            Y = 1
            pc = 3
        elif pc == 3:
            pc = STOP if X == pid else DOWN
    return pc, steps


def main() -> None:
    # 1. Solo execution: constant 4 atomic steps -> STOP for every process ID
    for pid in range(1, 20):
        res, steps = solo_run_steps(pid)
        assert res == STOP and steps == 4

    # 2. Exhaustive interleaving model-check for n = 2 and n = 3
    v2, t2, ms2 = model_check_splitter(2)
    assert ms2 == 1 and t2 > 0
    v3, t3, ms3 = model_check_splitter(3)
    assert ms3 == 1 and t3 > 0

    payload = (
        f"solo_steps=4_STOP|n2:states={v2},term={t2},max_stop={ms2}|"
        f"n3:states={v3},term={t3},max_stop={ms3}|all_invariants=True"
    )
    sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print(f"AUDIT: {payload}")
    print(f"SHA256-16: {sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
