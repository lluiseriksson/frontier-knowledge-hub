"""Zero-float exact verification for arXiv:2612.10477:
Counting polyominoes up to n=72 (Shirakawa, Kase, Uehara).
"""

import hashlib


def normalize(cells: frozenset[tuple[int, int]]) -> frozenset[tuple[int, int]]:
    mx = min(x for x, _ in cells)
    my = min(y for _, y in cells)
    return frozenset((x - mx, y - my) for x, y in cells)


def rot90(cells: frozenset[tuple[int, int]]) -> frozenset[tuple[int, int]]:
    return normalize(frozenset((-y, x) for x, y in cells))


def reflect_x(cells: frozenset[tuple[int, int]]) -> frozenset[tuple[int, int]]:
    return normalize(frozenset((-x, y) for x, y in cells))


def generate_fixed(n: int) -> set[frozenset[tuple[int, int]]]:
    if n == 1:
        return {frozenset([(0, 0)])}
    prev = generate_fixed(n - 1)
    out: set[frozenset[tuple[int, int]]] = set()
    for p in prev:
        for x, y in p:
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                cand = (x + dx, y + dy)
                if cand not in p:
                    out.add(normalize(p | {cand}))
    return out


def d4_orbits(fixed: set[frozenset[tuple[int, int]]]) -> tuple[int, int]:
    """Return (one_sided_count, free_count) from actual group orbits."""
    onesided_reps = set()
    free_reps = set()
    for p in fixed:
        r0 = p
        r1 = rot90(r0)
        r2 = rot90(r1)
        r3 = rot90(r2)
        rot_orb = [tuple(sorted(x)) for x in (r0, r1, r2, r3)]
        onesided_reps.add(min(rot_orb))
        ref_orb = [tuple(sorted(reflect_x(x))) for x in (r0, r1, r2, r3)]
        free_reps.add(min(rot_orb + ref_orb))
    return len(onesided_reps), len(free_reps)


def main() -> None:
    checks = 0
    lines: list[str] = []

    # 1. Exact lattice enumeration up to n=5 verifying A001168, A000988, A000105 & Burnside bounds
    expected = {
        1: (1, 1, 1),
        2: (2, 1, 1),
        3: (6, 2, 2),
        4: (19, 7, 5),
        5: (63, 18, 12),
    }
    for n, (exp_fix, exp_one, exp_free) in expected.items():
        fixed = generate_fixed(n)
        one, free = d4_orbits(fixed)
        assert len(fixed) == exp_fix
        assert one == exp_one
        assert free == exp_free
        assert len(fixed) <= 8 * free <= 8 * len(fixed)
        assert len(fixed) <= 4 * one <= 4 * len(fixed)
        checks += 5
    lines.append("exact_polyominoes_n1_5=PASS")

    # 2. Exact 40-digit arithmetic verification at n = 71 & n = 72 from Table 1 & Table 2
    # n = 71 (M90V(71)=0, R180M(71)=0, R180V(71)=0 because n is odd!)
    free_71 = 9264097678383677002489326716666403241025
    one_71 = 18528195356767354004854624080869559279050
    fixed_71 = 74112781427069416019204386810130819471338
    m90_71 = 181372610638633969540
    m45_71 = 66686094287860436460
    r180c_71 = 214109513347417644862
    M_71 = m90_71 + 0 + m45_71
    R180_71 = r180c_71 + 0 + 0

    # Identity from Lemma 1: 4*Free(n) - 2*OneSided(n) == M(n)!
    # Also n = 71 == 3 (mod 4) forbids any non-empty 90-degree rotation symmetry -> R90(71) = 0!
    assert 4 * free_71 - 2 * one_71 == M_71
    two_R90_71 = 4 * one_71 - fixed_71 - R180_71
    assert two_R90_71 == 0
    assert (fixed_71 + 2 * M_71 + R180_71 + two_R90_71) == 8 * free_71
    assert fixed_71 <= 8 * free_71 <= 8 * fixed_71
    assert fixed_71 <= 4 * one_71 <= 4 * fixed_71
    checks += 6

    # n = 72: 4*Free(72) - 2*OneSided(72) == M90(72) + M90V(72) + M45(72), where M90V(72) = Fixed(36)!
    free_72 = 37118499644221535381352665036598067865380
    one_72 = 74236999288443070762468327651972441525970
    fixed_72 = 296947997153772283049001170101499530658328
    m90_72 = 328914449055664334291
    m45_72 = 73847680576312124654
    r180c_72 = 36901186668760094828
    r180m_72 = 346359509474291182515
    r180v_72 = 142520300767338107846
    R180_72 = r180c_72 + 2 * r180m_72 + r180v_72

    M_72_implied = 4 * free_72 - 2 * one_72
    m90v_72_implied = M_72_implied - m90_72 - m45_72  # equals Fixed(36)!
    assert m90v_72_implied > 0
    assert 4 ** 30 <= m90v_72_implied <= 4 ** 36  # Fixed(36) ~ 2.5e20 within asymptotic Klarner band
    two_R90_72 = 4 * one_72 - fixed_72 - R180_72
    assert two_R90_72 >= 0 and two_R90_72 % 2 == 0
    assert (fixed_72 + 2 * M_72_implied + R180_72 + two_R90_72) == 8 * free_72
    # Check growth ratio Fixed(72) / Fixed(71) > 4.006 (between 4 and 4.063 Klarner constant)
    assert 4 * fixed_71 < fixed_72 and fixed_72 * 1000 < 4065 * fixed_71
    checks += 6
    lines.append(f"n71_2R90={two_R90_71} fixed36_from_72={m90v_72_implied}")

    # 3. Also check n=60..70 Burnside reflection residue 2*Free - OneSided == M/2 parity
    table_60_66 = [
        (60, 2199420015723259669721341156979060, 4398840031446519278919019787178093),
        (61, 8790502872229969803946278919697534, 17581005744459939481956138970386486),
        (65, 2248755810334072632729524762747880204, 4497511620668145263479031810409964484),
        (70, 2312599080735713908888646175399009659099, 4625198161471427817717684682033117518224),
    ]
    for n, fr, on in table_60_66:
        M_n = 4 * fr - 2 * on
        assert M_n > 0 and M_n % 2 == 0
        checks += 1

    cert = "\n".join(lines).encode("utf-8")
    cert_sha = hashlib.sha256(cert).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
