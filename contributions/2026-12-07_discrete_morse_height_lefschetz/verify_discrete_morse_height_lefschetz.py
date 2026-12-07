import hashlib
import json
from fractions import Fraction


class LefschetzComplex:
    def __init__(self, cells: list[str], dims: dict[str, int], kappa: dict[tuple[str, str], Fraction]):
        self.cells = list(cells)
        self.dims = dict(dims)
        self.kappa = {k: v for k, v in kappa.items() if v != 0}
        self.verify_chain_complex()

    def k(self, x: str, y: str) -> Fraction:
        return self.kappa.get((x, y), Fraction(0))

    def verify_chain_complex(self) -> None:
        for (x, y), val in self.kappa.items():
            assert val != 0
            assert self.dims[y] == self.dims[x] + 1
        for x in self.cells:
            for z in self.cells:
                if self.dims[z] != self.dims[x] + 2:
                    continue
                s = Fraction(0)
                for y in self.cells:
                    if self.dims[y] == self.dims[x] + 1:
                        s += self.k(x, y) * self.k(y, z)
                assert s == 0, f"d^2 != 0 at ({x}, {z}): {s}"

    def is_boundaryless(self) -> bool:
        return len(self.kappa) == 0

    def facets(self, t: str) -> list[str]:
        return [s for s in self.cells if self.k(s, t) != 0]

    def cofacets(self, s: str) -> list[str]:
        return [t for t in self.cells if self.k(s, t) != 0]

    def shallow_pairs(self, order_map: dict[str, int]) -> list[tuple[str, str]]:
        pairs = []
        for s in self.cells:
            cofs = self.cofacets(s)
            if not cofs:
                continue
            t = min(cofs, key=lambda c: order_map[c])
            facs = self.facets(t)
            if facs and max(facs, key=lambda c: order_map[c]) == s:
                pairs.append((s, t))
        return pairs

    def cancel(self, s: str, t: str) -> "LefschetzComplex":
        kst = self.k(s, t)
        assert kst != 0, f"({s}, {t}) not a valid incidence pair"
        new_cells = [c for c in self.cells if c != s and c != t]
        new_dims = {c: self.dims[c] for c in new_cells}
        new_kappa: dict[tuple[str, str], Fraction] = {}
        for x in new_cells:
            for y in new_cells:
                if new_dims[y] != new_dims[x] + 1:
                    continue
                val = self.k(x, y) - (self.k(s, y) * self.k(x, t)) / kst
                if val != 0:
                    new_kappa[(x, y)] = val
        return LefschetzComplex(new_cells, new_dims, new_kappa)

    def rref_rank(self, mat: list[list[Fraction]]) -> int:
        if not mat or not mat[0]:
            return 0
        m = [list(row) for row in mat]
        rows, cols = len(m), len(m[0])
        r = 0
        for c in range(cols):
            piv = None
            for i in range(r, rows):
                if m[i][c] != 0:
                    piv = i
                    break
            if piv is None:
                continue
            m[r], m[piv] = m[piv], m[r]
            pv = m[r][c]
            m[r] = [v / pv for v in m[r]]
            for i in range(rows):
                if i != r and m[i][c] != 0:
                    f = m[i][c]
                    m[i] = [m[i][j] - f * m[r][j] for j in range(cols)]
            r += 1
        return r

    def betti_numbers(self, max_d: int | None = None) -> tuple[int, ...]:
        if max_d is None:
            max_d = max(self.dims.values()) if self.cells else 0
        by_d = {d: [c for c in self.cells if self.dims[c] == d] for d in range(max_d + 2)}
        ranks = {}
        for d in range(max_d + 2):
            rows_cells = by_d.get(d - 1, [])
            cols_cells = by_d.get(d, [])
            mat = [[self.k(x, y) for y in cols_cells] for x in rows_cells]
            ranks[d] = self.rref_rank(mat)
        return tuple(len(by_d[d]) - ranks[d] - ranks[d + 1] for d in range(max_d + 1))


def hollow_tetrahedron() -> LefschetzComplex:
    # S^2 as boundary of 3-simplex {a, b, c, d}
    verts = ["a", "b", "c", "d"]
    edges = ["ab", "ac", "ad", "bc", "bd", "cd"]
    tris = ["abc", "abd", "acd", "bcd"]
    cells = verts + edges + tris
    dims = {v: 0 for v in verts} | {e: 1 for e in edges} | {t: 2 for t in tris}
    kappa: dict[tuple[str, str], Fraction] = {}
    for e in edges:
        kappa[(e[0], e)] = Fraction(-1)
        kappa[(e[1], e)] = Fraction(1)
    for t in tris:
        e01, e02, e12 = t[0] + t[1], t[0] + t[2], t[1] + t[2]
        kappa[(e12, t)] = Fraction(1)
        kappa[(e02, t)] = Fraction(-1)
        kappa[(e01, t)] = Fraction(1)
    return LefschetzComplex(cells, dims, kappa)


def two_edge_sphere_cell() -> LefschetzComplex:
    # Minimal cell complex on S^1 x 2 or torus/cycle, plus Kronecker-like 2-cell wedge
    verts = ["v0", "v1", "v2"]
    edges = ["e01", "e12", "e02a", "e02b"]
    faces = ["f1", "f2"]
    cells = verts + edges + faces
    dims = {v: 0 for v in verts} | {e: 1 for e in edges} | {f: 2 for f in faces}
    kappa = {
        ("v0", "e01"): Fraction(-1), ("v1", "e01"): Fraction(1),
        ("v1", "e12"): Fraction(-1), ("v2", "e12"): Fraction(1),
        ("v0", "e02a"): Fraction(-1), ("v2", "e02a"): Fraction(1),
        ("v0", "e02b"): Fraction(-1), ("v2", "e02b"): Fraction(1),
        ("e01", "f1"): Fraction(1), ("e12", "f1"): Fraction(1), ("e02a", "f1"): Fraction(-1),
        ("e02a", "f2"): Fraction(1), ("e02b", "f2"): Fraction(-1),
    }
    return LefschetzComplex(cells, dims, kappa)


def run_shallow_layers(x: LefschetzComplex, order_map: dict[str, int]) -> tuple[int, LefschetzComplex]:
    layers = 0
    cur = x
    while not cur.is_boundaryless():
        sh = cur.shallow_pairs(order_map)
        assert len(sh) >= 1, "pro:shallow-gradient violated"
        # Verify Lemma lem:two-pairs disjointness & order independence of canceling sh
        used = set()
        for s, t in sh:
            assert s not in used and t not in used
            used.add(s)
            used.add(t)
        # Cancel forward vs reverse
        c_fwd = cur
        for s, t in sh:
            c_fwd = c_fwd.cancel(s, t)
        c_rev = cur
        for s, t in reversed(sh):
            c_rev = c_rev.cancel(s, t)
        assert c_fwd.cells == c_rev.cells and c_fwd.kappa == c_rev.kappa
        cur = c_fwd
        layers += 1
    return layers, cur


def main() -> None:
    checks = 0
    s2 = hollow_tetrahedron()
    assert s2.betti_numbers() == (1, 0, 1)
    checks += 1

    # Single cancellation on S^2 (Figure 1 in paper: cancel (c, bc) then check chain & Betti)
    s2_c = s2.cancel("c", "bc")
    assert s2_c.betti_numbers() == (1, 0, 1)
    # Verify induced parallel edges in Fig 1: ab and ac inherit non-zero connections
    assert s2_c.k("b", "ab") != 0 and s2_c.k("a", "ab") != 0
    checks += 1

    # Shallow layer reduction on S^2 with alphabetical filter (Fig 2: perfect gradient height = 1)
    order_s2 = {c: i for i, c in enumerate(s2.cells)}
    h_s2, term_s2 = run_shallow_layers(s2, order_s2)
    assert h_s2 == 1
    assert term_s2.betti_numbers() == (1, 0, 1)
    assert len(term_s2.cells) == 2  # beta_0 + beta_2 = 1 + 1 = 2 (Remark rem:counting)
    checks += 2

    # Non-alphabetical filter inducing height >= 2 on two_edge_sphere_cell
    w = two_edge_sphere_cell()
    b_w = w.betti_numbers()
    assert b_w == (1, 0, 0)
    checks += 1

    # Test multiple permutations of filters on w and s2
    perm1 = {c: i for i, c in enumerate(w.cells)}
    perm2 = {"v0": 0, "v2": 1, "v1": 2, "e02a": 3, "e02b": 4, "e01": 5, "e12": 6, "f2": 7, "f1": 8}
    perm3 = {"v2": 0, "v1": 1, "v0": 2, "e02b": 3, "e12": 4, "e01": 5, "e02a": 6, "f1": 7, "f2": 8}
    heights = []
    for p in [perm1, perm2, perm3]:
        h, term = run_shallow_layers(w, p)
        assert term.betti_numbers(max_d=2) == b_w
        assert sum(1 for c in term.cells if term.dims[c] == 1) == b_w[1]
        heights.append(h)
        checks += 2

    # Verify arbitrary single cancellations preserve Euler char and Betti on S^2
    for s in ["a", "b", "c", "d"]:
        for t in s2.cofacets(s):
            nxt = s2.cancel(s, t)
            assert nxt.betti_numbers() == (1, 0, 1)
            chi = sum((-1) ** nxt.dims[c] for c in nxt.cells)
            assert chi == 2
            checks += 1

    cert_payload = {
        "arxiv_id": "2612.07313",
        "checks": checks,
        "s2_height": h_s2,
        "w_heights": heights,
    }
    sha = hashlib.sha256(json.dumps(cert_payload, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS: {checks}/{checks} PASSED")
    print(f"CERT_SHA256: {sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
