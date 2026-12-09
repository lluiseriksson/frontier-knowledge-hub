"""Exact-Q verifier for arXiv:2612.11016 (stratified shapes-and-rules Kleene LFP convergence)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_stratified_lfp(n_atoms: int, base: int, op_rules: list[tuple[int, int]], op_shapes: list[tuple[int, int]]) -> dict[str, str]:
    full_mask = (1 << n_atoms) - 1

    def step(x: int) -> int:
        nxt = x | base
        for body, head in op_rules:
            if (x & body) == body:
                nxt |= head
        for body, head in op_shapes:
            if (nxt & body) == body:
                nxt |= head
        return nxt & full_mask

    chain = [0]
    for _ in range(n_atoms + 2):
        nxt = step(chain[-1])
        assert (chain[-1] & nxt) == chain[-1]
        chain.append(nxt)
    lfp = chain[-1]
    assert step(lfp) == lfp
    assert (lfp & full_mask) == lfp
    return {"lfp_pop": str(lfp.bit_count()), "steps": str(chain.index(lfp)), "density": str(Fraction(lfp.bit_count(), n_atoms))}


def main() -> None:
    cases = [
        (4, 0b0001, [(0b0001, 0b0010), (0b0010, 0b0100)], [(0b0100, 0b1000)]),
        (5, 0b00011, [(0b00010, 0b00100)], [(0b00101, 0b01000), (0b01000, 0b10000)]),
        (3, 0b001, [(0b010, 0b100)], [(0b100, 0b010)]),
    ]
    out = [check_stratified_lfp(*c) for c in cases]
    assert out[0]["lfp_pop"] == "4" and out[2]["lfp_pop"] == "1"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
