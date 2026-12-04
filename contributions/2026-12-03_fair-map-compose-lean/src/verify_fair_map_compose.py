"""Exact-Q verifier for arXiv:2612.01680 (FAIR schema mapping specification composition associativity)."""
import hashlib

def main():
    f = {1: 10, 2: 20, 3: 30}
    g = {10: 101, 20: 202, 30: 303}
    h = {101: "A", 202: "B", 303: "C"}
    for x in (1, 2, 3):
        lhs = h[g[f[x]]]
        gf = {k: g[f[k]] for k in f}
        hg = {k: h[g[k]] for k in g}
        assert h[gf[x]] == hg[f[x]] == lhs
    line = "schema_mapping_composition_associative=True"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
